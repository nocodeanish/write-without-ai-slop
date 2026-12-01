#!/usr/bin/env python3
"""Unit tests for check_text.py. Standard library only.

Run: python3 -m unittest discover -s scripts -p "test_*.py"

Each test states what it protects, the wrong result it rejects, and what a
pass does not prove. Texts are invented. Long dashes are built from code points,
as in check_text.py.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from check_text import check  # noqa: E402

EN_DASH = chr(0x2013)


def kinds(findings):
    """Return the check names that fired, such as 'quotes' or 'dashes'."""
    return {line.split(":", 1)[0] for line in findings}


class GermanQuotes(unittest.TestCase):
    def test_german_quote_dropped(self):
        """protects: a quoted German passage in „…“ survives a rewrite.
        fails_when: the passage is missing from the output and no finding is returned.
        no_claim: correct pairing of nested quotes."""
        original = "Er sagte: „Wir liefern die Bestellung am Dienstag aus.“ Das passt."
        output = "Er sagte, die Lieferung kommt bald. Das passt."
        self.assertIn("quotes", kinds(check(original, output)))

    def test_guillemet_quote_dropped(self):
        """protects: the same for German »…« and Swiss «…».
        fails_when: either dropped quote returns no finding.
        no_claim: nested quotes inside guillemets."""
        for original in (
            "Sie schrieb: »Die Zufahrt bleibt bis Freitag gesperrt.« Danke.",
            "«Die Zufahrt bleibt bis Freitag gesperrt», schreibt die Gemeinde.",
        ):
            with self.subTest(original=original):
                output = "Die Gemeinde meldet eine Sperrung."
                self.assertIn("quotes", kinds(check(original, output)))

    def test_english_quote_still_caught(self):
        """protects: no regression for "…" and “…” quotes.
        fails_when: a dropped English quote returns no finding.
        no_claim: none beyond protects."""
        for original in (
            'He said: "We ship the order on Tuesday." Good.',
            "He said: “We ship the order on Tuesday.” Good.",
        ):
            with self.subTest(original=original):
                self.assertIn("quotes", kinds(check(original, "He said it ships soon. Good.")))

    def test_german_quote_in_english_text(self):
        """protects: an English text that quotes German in „…“ gets its quote checked too.
        fails_when: the German quote is dropped and no finding is returned.
        no_claim: that English answers change in any other way."""
        original = "The sign said „Bitte nicht stören während der Sitzung“ in red letters."
        output = "The sign asked people not to disturb the meeting."
        self.assertIn("quotes", kinds(check(original, output)))


class GermanLeftovers(unittest.TestCase):
    def test_german_leftover(self):
        """protects: »Ich hoffe, das hilft Ihnen weiter« and the Tier 1 openers »Gerne! Hier ist …« and
        »Natürlich! Hier ist …« in the output are flagged when not in the original.
        fails_when: no finding is returned for one of them.
        no_claim: leftovers that are not on the list, or whether the line is aimed at the reader."""
        original = "Die Bestellung 4471 kommt am Dienstag."
        for output in (
            "Die Bestellung 4471 kommt am Dienstag. Ich hoffe, das hilft Ihnen weiter!",
            "Gerne! Hier ist Ihre überarbeitete Nachricht:\n\nDie Bestellung 4471 kommt am Dienstag.",
            "Natürlich! Hier ist der Text:\n\nDie Bestellung 4471 kommt am Dienstag.",
        ):
            with self.subTest(output=output):
                self.assertIn("leftovers", kinds(check(original, output)))


class GermanDashes(unittest.TestCase):
    def test_single_en_dash_allowed(self):
        """protects: one spaced Gedankenstrich per paragraph is not flagged.
        fails_when: a dash finding is returned.
        no_claim: the em dash rule, which is model-only."""
        text = "Wir liefern am Dienstag " + EN_DASH + " pünktlich wie immer."
        self.assertNotIn("dashes", kinds(check(text, text)))
        self.assertNotIn("dashes", kinds(check(text, text, lang="de")))

    def test_german_dash_pair_is_one_aside(self):
        """protects: the sentence »Die Freigabe gilt, auch nachts, nur für den Haupteingang.« written with a spaced en-dash pair instead of the commas gives no dash finding with lang="de".
        fails_when: a dash finding is returned.
        no_claim: whether the dashes should have been commas, which is the model's call."""
        text = "Die Freigabe gilt %s auch nachts %s nur für den Haupteingang." % (EN_DASH, EN_DASH)
        self.assertNotIn("dashes", kinds(check(text, text, lang="de")))

    def test_dash_pair_still_two_in_english(self):
        """protects: the same sentence shape with the default lang="en" still reports 2 long dashes.
        fails_when: no dash finding is returned.
        no_claim: UK style, which is out of scope."""
        text = "The release applies %s even at night %s only to the main entrance." % (EN_DASH, EN_DASH)
        self.assertIn("dashes: paragraph 1 has 2 long dashes", check(text, text))

    def test_german_ranges_not_counted(self):
        """protects: with lang="de", unspaced en dashes in ranges (Monday to Friday, 9 to 17 Uhr) and the
        Austrian price notation (40 euros, comma, en dash) are not counted as long dashes; English still counts them.
        fails_when: a dash finding is returned for German, or none for English.
        no_claim: a spaced dash used as a range, which German style does not use."""
        text = "Geöffnet Mo%sFr von 9%s17 Uhr, Nenngeld € 40,%s pro Person." % (EN_DASH, EN_DASH, EN_DASH)
        self.assertNotIn("dashes", kinds(check(text, text, lang="de")))
        self.assertIn("dashes", kinds(check(text, text)))

    def test_dash_pair_around_date_or_abbreviation_is_one_aside(self):
        """protects: a German dash pair whose insertion holds »3. Dezember«, »Dr.«, »ca.«, »z. B.«, »zzgl. MwSt.«,
        »12. Dez.«, »Mo.« or ends in »!« counts as one aside.
        fails_when: the period or exclamation mark inside the insertion splits the sentence and a dash finding is returned.
        no_claim: every German abbreviation; only the listed ones, digits and single letters are known."""
        for inner in (
            "geplant für den 3. Dezember", "Dr. Hofmann ist im Urlaub", "ca. 300 Euro", "z. B. Möbel",
            "59 Euro zzgl. MwSt.", "bis 12. Dez.", "ab Mo. 9 Uhr", "endlich!",
        ):
            with self.subTest(inner=inner):
                text = "Die Lieferung %s %s %s kommt später." % (EN_DASH, inner, EN_DASH)
                self.assertNotIn("dashes", kinds(check(text, text, lang="de")))

    def test_sentence_ends_after_closing_quote(self):
        """protects: a period after an ordinary word, or »!“« or »?«« followed by a space, ends a sentence, so two single dashes in two sentences count as two.
        fails_when: the two sentences merge and their dashes count as one pair, so no finding is returned.
        no_claim: whether two dashes in one sentence are one aside or two separate dashes."""
        for text in (
            "Er rief: „Komm %s sofort!“ Sie ging %s allein." % (EN_DASH, EN_DASH),
            "Wir liefern am Dienstag %s pünktlich. Die Rechnung folgt %s per Post." % (EN_DASH, EN_DASH),
            "Sie fragte: »Kommt ihr %s wirklich?« Er sagte %s nein." % (EN_DASH, EN_DASH),
        ):
            with self.subTest(text=text):
                self.assertIn("dashes: paragraph 1 has 2 long dashes", check(text, text, lang="de"))

    def test_german_dashes_that_still_count(self):
        """protects: with lang="de", em dashes count one each, and only a pair of spaced en dashes in one sentence is one aside: three count three.
        fails_when: the German count drops em dashes, or folds more than two spaced en dashes into one aside, and the exact dash finding is missing.
        no_claim: whether an em dash is ever right in German, which is the model's call."""
        em_dash = chr(0x2014)
        for text, finding in (
            ("Die Freigabe gilt %s auch nachts %s nur für den Haupteingang." % (em_dash, em_dash), "dashes: paragraph 1 has 2 long dashes"),
            ("Die Lieferung %s wie besprochen %s kommt %s leider später." % (EN_DASH, EN_DASH, EN_DASH), "dashes: paragraph 1 has 3 long dashes"),
        ):
            with self.subTest(text=text):
                self.assertIn(finding, check(text, text, lang="de"))

    def test_list_markers_not_counted(self):
        """protects: en dashes used as list markers at the start of a line are not long dashes in German.
        fails_when: a three-item en-dash list returns a dash finding.
        no_claim: an aside dash inside a list item, which still counts."""
        text = "Bitte mitbringen:\n%s Brot\n%s Milch\n%s Eier" % (EN_DASH, EN_DASH, EN_DASH)
        self.assertNotIn("dashes", kinds(check(text, text, lang="de")))

    def test_line_break_ends_a_sentence(self):
        """protects: with lang="de", a line break ends a sentence, so a post with one dash on each of two lines, or two
        list items with one dash each, counts two dashes.
        fails_when: the two lines merge into one sentence, their dashes count as one pair and no finding is returned.
        no_claim: hard-wrapped prose, where a pair split across two lines now counts as two dashes."""
        for text in (
            "Wir liefern am Dienstag %s pünktlich wie immer\nDie Rechnung folgt %s per Post" % (EN_DASH, EN_DASH),
            "Bitte mitbringen:\n%s Brot %s frisch vom Bäcker\n%s Milch %s gut gekühlt" % (EN_DASH, EN_DASH, EN_DASH, EN_DASH),
        ):
            with self.subTest(text=text):
                self.assertIn("dashes: paragraph 1 has 2 long dashes", check(text, text, lang="de"))

    def test_long_paragraph_splits_in_linear_time(self):
        """protects: splitting one German paragraph into sentences looks back only at the word before each period, so
        10,000 abbreviations take well under a second.
        fails_when: the split rescans the open sentence at every period and takes over 2 seconds.
        no_claim: a speed target; the bound only separates linear from quadratic."""
        import time
        text = "Siehe " + " ".join("Nr. %d" % i for i in range(10000)) + " am Ende."
        started = time.perf_counter()
        check(text, text, lang="de")
        self.assertLess(time.perf_counter() - started, 2.0)


class QuotePairs(unittest.TestCase):
    def test_short_guillemet_terms_not_a_quote(self):
        """protects: the text between two short guillemet terms (»Basic«, «Pro») is not treated as a quote.
        fails_when: a rewrite of that text returns a quotes finding.
        no_claim: nested quotes."""
        original = "Das Abo «Basic» kostet weniger als das Abo «Pro» und bietet mehr."
        output = "Das Abo «Basic» ist billiger als «Pro»."
        self.assertNotIn("quotes", kinds(check(original, output, lang="de")))

    def test_short_quote_does_not_hide_the_next_quote(self):
        """protects: a long quote after a short one is still checked.
        fails_when: changing a word in the long quote returns no quotes finding.
        no_claim: quotes shorter than 12 characters, which are never checked."""
        original = "Er sagte «Ja» und schrieb danach «Die Tür bleibt heute zu»."
        output = "Er sagte «Ja» und schrieb danach «Die Tür bleibt morgen zu»."
        self.assertIn("quotes", kinds(check(original, output, lang="de")))

    def test_english_quote_with_guillemet_inside(self):
        """protects: an English “…” quote that contains a guillemet is checked as on main.
        fails_when: changing the quote returns no quotes finding.
        no_claim: none beyond protects."""
        original = "“Use « to open the quote in the editor.”"
        output = "“Skip « to open the quote in the editor.”"
        self.assertIn("quotes", kinds(check(original, output)))

    def test_guillemet_arrows_not_a_quote(self):
        """protects: arrow links such as »Sign up »« in English text are not read as quotes.
        fails_when: rewriting the text between two arrows returns a quotes finding.
        no_claim: none beyond protects."""
        original = "Read the guide »\n\nSign-up runs until February for every team. Sign up »"
        output = "Read the guide »\n\nSign up by February. Sign up »"
        self.assertNotIn("quotes", kinds(check(original, output)))

    def test_back_and_forward_arrows_not_a_quote(self):
        """protects: regression, a back link (« All posts) and a forward link (Read the full story ») in English copy do not pair into one «…» quote, as on main.
        fails_when: rewriting the copy between the two arrows, or dropping an arrow line, returns a quotes finding.
        no_claim: real «…» quotes, which test_guillemet_quote_dropped covers; French quotes with inner spaces."""
        for original, output in (
            (
                "« All posts\n\nOur spring sale runs until the end of March for every member.\n\nRead the full story »",
                "« All posts\n\nThe spring sale ends in March.\n\nRead the full story »",
            ),
            (
                "« Older posts | Newer posts »\n\nOur spring sale runs until the end of March.",
                "Our spring sale ends in March.",
            ),
        ):
            with self.subTest(original=original):
                self.assertNotIn("quotes", kinds(check(original, output)))


class SwissNumbersAndUrls(unittest.TestCase):
    def test_swiss_amount_kept_whole(self):
        """protects: a Swiss amount with an apostrophe (»Fr. 1'250.50«) is one number, so dropping a digit group is caught.
        fails_when: »Fr. 250.50« in the output returns no numbers finding.
        no_claim: amounts grouped with spaces."""
        for mark in ("'", "’"):
            with self.subTest(mark=mark):
                original = "Die Kosten von Fr. 1%s250.50 übernimmt die Gemeinde." % mark
                output = "Die Kosten von Fr. 250.50 übernimmt die Gemeinde."
                self.assertIn("numbers", kinds(check(original, output, lang="de")))

    def test_swiss_mark_swap_is_not_a_new_number(self):
        """protects: regression, swapping the thousands mark between ' and ’ (»Fr. 1'250.50« to »Fr. 1’250.50«) keeps the number, so no numbers finding, as on main.
        fails_when: the swap in either direction returns a numbers finding.
        no_claim: a mark changed to a space or a period, which changes the number string."""
        for before, after in (("'", "’"), ("’", "'")):
            with self.subTest(before=before, after=after):
                original = "Die Kosten von Fr. 1%s250.50 übernimmt die Gemeinde." % before
                output = "Die Gemeinde übernimmt die Kosten von Fr. 1%s250.50." % after
                self.assertNotIn("numbers", kinds(check(original, output)))

    def test_url_inside_german_quotes(self):
        """protects: changing "…" to „…“ around a URL is not a new URL.
        fails_when: a urls finding is returned.
        no_claim: URLs that end in other punctuation."""
        original = 'Siehe "https://example.org/preise".'
        output = "Siehe „https://example.org/preise“."
        self.assertNotIn("urls", kinds(check(original, output, lang="de")))

    def test_url_with_apostrophe_in_path(self):
        """protects: regression vs main, a URL whose path holds a curly apostrophe is read whole, so changing the part
        after it is a new URL, while the mark that closes a ‚…‘ or ‘…’ quote around a URL is not part of it.
        fails_when: no urls finding is returned for the changed path, or one is returned for the quote swap.
        no_claim: a straight apostrophe inside a URL, which still ends it."""
        original = "Details: https://example.org/O’Brien/billing"
        output = "Details: https://example.org/O’Brien/admin"
        self.assertIn("urls", kinds(check(original, output)))
        for quoted in ("Siehe ‚https://example.org/preise‘.", "See ‘https://example.org/preise’."):
            with self.subTest(quoted=quoted):
                self.assertNotIn("urls", kinds(check('Siehe "https://example.org/preise".', quoted, lang="de")))


class LeftoverWords(unittest.TestCase):
    def test_ordinary_german_not_a_leftover(self):
        """protects: »tolle Fragen«, »als KI, weil«, and »Gerne«/»Natürlich« without »! Hier ist« in ordinary German are not chatbot leftovers.
        fails_when: a leftovers finding is returned.
        no_claim: other German phrases."""
        for output in (
            "Die Kinder haben tolle Fragen gestellt.", "Das Tool gilt rechtlich nicht als KI, weil es keine Regeln lernt.",
            "Natürlich kommt die Lieferung am Dienstag. Gerne helfen wir weiter.",
        ):
            with self.subTest(output=output):
                self.assertNotIn("leftovers", kinds(check("Die Kinder wollten vieles wissen.", output, lang="de")))

    def test_knowledge_hedge_is_not_a_cutoff(self):
        """protects: a person's »Stand meines Wissens« (as far as I know) stays; only the model's cutoff line is a leftover.
        fails_when: the hedge returns a leftovers finding, or »Mein Wissensstand reicht bis …« returns none.
        no_claim: »Stand meines Wissens« followed by a date, which only the model can judge."""
        original = "Der Termin ist offen."
        self.assertNotIn("leftovers", kinds(check(original, "Stand meines Wissens ist der Termin offen.", lang="de")))
        self.assertIn("leftovers", kinds(check(original, "Mein Wissensstand reicht bis Oktober 2023. Der Termin ist offen.", lang="de")))


class CommandLine(unittest.TestCase):
    def run_main(self, *flags):
        import tempfile
        import check_text
        text = "Die Freigabe gilt %s auch nachts %s nur für den Haupteingang.\n" % (EN_DASH, EN_DASH)
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "text.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            with open(os.devnull, "w") as devnull:
                stdout, sys.stdout = sys.stdout, devnull
                try:
                    return check_text.main(["check_text.py", path, path, *flags])
                finally:
                    sys.stdout = stdout

    def test_lang_flag_forms(self):
        """protects: --lang de, --lang=de and regional tags (de-CH, de_AT, DE) select the German dash count.
        fails_when: any of them exits 1 on a German dash pair, or English exits 0.
        no_claim: languages other than en and de."""
        for flags in (("--lang", "de"), ("--lang=de",), ("--lang", "de-CH"), ("--lang", "de_AT"), ("--lang=DE",)):
            with self.subTest(flags=flags):
                self.assertEqual(self.run_main(*flags), 0)
        self.assertEqual(self.run_main(), 1)

    def test_bad_lang_is_usage_error(self):
        """protects: a missing or unknown --lang value is a usage error, not a silent English run.
        fails_when: the exit code is not 2.
        no_claim: none beyond protects."""
        for flags in (("--lang",), ("--lang=fr",), ("--lang", "xx")):
            with self.subTest(flags=flags):
                self.assertEqual(self.run_main(*flags), 2)


if __name__ == "__main__":
    unittest.main()
