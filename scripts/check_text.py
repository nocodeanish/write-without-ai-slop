#!/usr/bin/env python3
"""Deterministic checks for write-without-ai-slop.

Usage:
    python3 check_text.py ORIGINAL OUTPUT [--allow-dashes] [--lang de]

Compares an original text with a rewritten one. Standard library only.
The model still judges voice and new claims. This script only checks what a
machine can check exactly:

  numbers   every number in OUTPUT is also in ORIGINAL
  urls      every URL in OUTPUT is also in ORIGINAL
  code      every fenced code block in ORIGINAL appears unchanged in OUTPUT
  quotes    every quoted passage of 3+ words and 12+ characters in ORIGINAL
            appears in OUTPUT, in "...", curly English, German low-high and
            guillemet quotes
  ids       every ticket ID (ABC-123), @mention and branch name (fix/name) in ORIGINAL appears in OUTPUT
  dashes    no paragraph in OUTPUT has more than one em or en dash
  leftovers no chatbot leftover phrase, English or German, appears in OUTPUT
  residue   no tool residue such as utm_source=chatgpt.com in OUTPUT

With --lang de (de-CH and de-AT work too), the dash check follows German
punctuation: em dashes and spaced en dashes count, but ranges (Mo-Fr, 9-17 Uhr
with an en dash), the Austrian price notation and list markers do not, and a
pair of spaced en dashes around one insertion in one sentence counts as one.
A line break ends a sentence.
Everything else is the same for every language.

Exit code 0 means no findings. 1 means findings. 2 means bad usage.
The em and en dash characters are built from code points so this file stays
free of the characters it checks for.
"""

import re
import sys

EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)

# A Swiss amount such as 1'250.50 is one number: an apostrophe followed by
# three digits groups thousands.
NUMBER = re.compile(r"\d(?:[\d,.]|['’](?=\d{3}))*%?")
# A curly apostrophe can sit inside a path (/O’Brien/); norm_url strips one
# that closes a quote.
URL = re.compile(r"https?://[^\s)\]>\"'“”„«»‚]+")
FENCE = re.compile(r"```.*?```", re.DOTALL)
# English quotes keep their earlier pattern, so English findings do not
# change. German and Swiss pairs are matched in full, short ones too, so the
# closing mark of a short quote never opens a false one. A guillemet quote has
# no space inside its marks, so arrow links (« Back, Next ») are not quotes.
# check() drops quotes under 12 characters.
QUOTE = re.compile(r"[\"“]([^\"”]{12,}?)[\"”]|„([^“”\"]+?)[“”]|»(?!\s)([^«»]+?)(?<!\s)«|«(?!\s)([^«»]+?)(?<!\s)»")
TICKET_ID = re.compile(r"\b[A-Z][A-Z0-9]+-\d+\b")
MENTION = re.compile(r"(?<![\w.])@[A-Za-z][\w-]*")
BRANCH = re.compile(r"\b(?:fix|feature|feat|chore|hotfix|bugfix|release)/[\w./-]+")

LEFTOVERS = [
    "certainly!",
    "great question",
    "i hope this helps",
    "hope this helps",
    "as an ai language model",
    "as an ai,",
    "as of my last update",
    "as of my knowledge cutoff",
    "ich hoffe, das hilft",
    "gerne! hier ist",
    "natürlich! hier ist",
    "als ki-sprachmodell",
    "mein wissensstand reicht",
    "gute frage!",
    "tolle frage!",
]
SPACED_EN_DASH = re.compile(r"(?<!\S)" + EN_DASH + r"(?!\S)")
LIST_MARKER = re.compile(r"(?m)^[ \t]*" + EN_DASH + r"[ \t]")
# A mark followed by a dash does not end a sentence: an aside such as
# »endlich!« keeps its closing dash in the same sentence.
SENTENCE_END = re.compile(r"[.!?][\"“”»«’']*\s+(?![\s" + EN_DASH + EM_DASH + "])")
# A period after one of these, a number or a single letter does not end a
# German sentence: »Dr. Hofmann«, »ca. 300«, »3. Dezember«, »z. B.«,
# »zzgl. MwSt.«, »Mo. 9 Uhr«, »12. Dez.«.
ABBREVIATIONS = {
    "abs", "abt", "apr", "aug", "bspw", "bzgl", "bzw", "ca", "dez", "di", "do", "dr",
    "ehem", "etc", "evtl", "feb", "ff", "fr", "geb", "gem", "ggf", "hr", "hrsg", "inkl",
    "jan", "jh", "jul", "jun", "kap", "lt", "max", "mi", "min", "mind", "mio", "mo",
    "mrd", "mtl", "mwst", "mär", "nov", "nr", "okt", "pkt", "prof", "sa", "sep", "sept",
    "sog", "st", "std", "str", "tel", "tsd", "usw", "vgl", "zzgl",
}
LANGS = ("en", "de")
RESIDUE = ["utm_source=chatgpt.com", "utm_source=openai", "turn0search", "contentreference", "oaicite"]


def norm_url(url):
    """Drop utm_ tracking parameters, so removing them is not a new URL."""
    url = re.sub(r"[?&]utm_[^&\s]*", "", url)
    return url.rstrip(".,;‘’")


def norm_numbers(text):
    """Return the set of numbers with trailing punctuation removed."""
    return {n.rstrip(".,").replace("’", "'") for n in NUMBER.findall(text)}


def sentences(paragraph):
    """Split one line of a German paragraph into sentences, keeping
    »3. Dezember«, »Dr.« and »z. B.« inside their sentence."""
    parts, start = [], 0
    for match in SENTENCE_END.finditer(paragraph):
        if paragraph[match.start()] == ".":
            # Only the word before the period matters, so look back a short way.
            word = re.search(r"(\w+)$", paragraph[max(start, match.start() - 40):match.start()])
            word = word.group(1) if word else ""
            if word.isdigit() or len(word) == 1 or word.lower() in ABBREVIATIONS:
                continue
        parts.append(paragraph[start:match.end()])
        start = match.end()
    parts.append(paragraph[start:])
    return parts


def count_dashes(paragraph, lang="en"):
    """Count the long dashes in one paragraph.

    German (lang="de"): em dashes and spaced en dashes count. Ranges (Mo-Fr
    with an en dash), the Austrian price notation and en dashes used as list
    markers do not, and a pair of spaced en dashes in one sentence is one
    aside. A line break ends a sentence: posts and lists put one thought on
    each line."""
    if lang != "de":
        return paragraph.count(EM_DASH) + paragraph.count(EN_DASH)
    count = 0
    for line in LIST_MARKER.sub("", paragraph).split("\n"):
        for sentence in sentences(line):
            spaced = len(SPACED_EN_DASH.findall(sentence))
            count += sentence.count(EM_DASH) + (1 if spaced == 2 else spaced)
    return count


def check(original, output, allow_dashes=False, quote_source=None, lang="en"):
    """quote_source: text whose quotes must survive. Defaults to original.
    Use it when original also holds request text that need not be repeated.
    Plain markers such as "[your name]" are allowed: the skill asks for them.
    lang: "de" applies the German dash count (see count_dashes)."""
    findings = []

    new_numbers = norm_numbers(output) - norm_numbers(original)
    if new_numbers:
        findings.append("numbers: not in original: " + ", ".join(sorted(new_numbers)))

    new_urls = {norm_url(u) for u in URL.findall(output)} - {norm_url(u) for u in URL.findall(original)}
    if new_urls:
        findings.append("urls: not in original: " + ", ".join(sorted(new_urls)))

    for block in FENCE.findall(original):
        if block not in output:
            findings.append("code: a fenced block from the original changed or is missing")

    for match in QUOTE.finditer(original if quote_source is None else quote_source):
        quote = next(group for group in match.groups() if group is not None)
        if len(quote) >= 12 and len(quote.split()) >= 3 and quote not in output:
            findings.append("quotes: changed or missing: " + quote[:60])

    # A ticket ID inside a branch name does not count as a standalone ID.
    plain_original = BRANCH.sub(" ", original)
    plain_output = BRANCH.sub(" ", output)
    for pattern, src, out in (
        (TICKET_ID, plain_original, plain_output),
        (MENTION, original, output),
        (BRANCH, original, output),
    ):
        lost = set(pattern.findall(src)) - set(pattern.findall(out))
        if lost:
            findings.append("ids: changed or missing: " + ", ".join(sorted(lost)))

    if not allow_dashes:
        for i, paragraph in enumerate(re.split(r"\n\s*\n", output), start=1):
            count = count_dashes(paragraph, lang)
            if count > 1:
                findings.append("dashes: paragraph %d has %d long dashes" % (i, count))

    lower = output.lower()
    for phrase in LEFTOVERS:
        if phrase in lower and phrase not in original.lower():
            findings.append("leftovers: " + phrase)
    for marker in RESIDUE:
        if marker in lower:
            findings.append("residue: " + marker)

    return findings


def main(argv):
    args, lang, rest = [], "en", argv[1:]
    while rest:
        arg = rest.pop(0)
        if arg == "--lang" or arg.startswith("--lang="):
            value = arg.partition("=")[2] if "=" in arg else (rest.pop(0) if rest else "")
            # de-CH, de_AT and DE all mean German.
            lang = value.lower().replace("_", "-").split("-")[0]
        elif not arg.startswith("--"):
            args.append(arg)
    allow_dashes = "--allow-dashes" in argv
    if len(args) != 2 or lang not in LANGS:
        print(__doc__)
        return 2
    try:
        with open(args[0], encoding="utf-8") as f:
            original = f.read()
        with open(args[1], encoding="utf-8") as f:
            output = f.read()
    except OSError as err:
        print("error: " + str(err))
        return 2
    findings = check(original, output, allow_dashes, lang=lang)
    for line in findings:
        print(line)
    if not findings:
        print("ok")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
