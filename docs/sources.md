# Sources

Where the rules come from. The skill does not read this file. Checked 2026-11-17. Review the word lists by 2027-05-17.

Labels: **official** is a maker's own guidance, **research** is a study, **real-use** is a practitioner or news source, **inference** means no source was found and the rule is a judgment.

## Patterns

- Wikipedia, "Signs of AI writing" (real-use, medium confidence): negative parallelism ("not X, but Y"), groups of three, setups, trailing "-ing" claims, puffed importance, false ranges, challenge-then-optimism, regression to the mean, elegant variation, and chatbot leftovers. Its editors call the list "observations, not rules": signs matter in combination.
- HBR, 2025-09-22, with BetterUp Labs and Stanford (real-use, low to medium; summary only): "workslop", content that "appears polished but lacks real substance". It also informs the email and Slack pages.
- Sameness across a batch and piled-up hedges: inference.

## Words

- Tier 2, first group: Kobak et al., arXiv 2406.07016 v4, 2025-02-19 (research, high). Words used far more in 2024 PubMed abstracts than expected, for example "delves" at 28 times its expected rate. Academic abstracts only, not posts, email or web copy.
- Tier 2, second group: GOV.UK A to Z style guide, "words to avoid" (official).
- Tier 2, third group (seamless, cutting-edge, unlock, tapestry and others): inference.
- Tier 3: Wikipedia (didactic disclaimers). "In order to": GOV.UK and digital.gov. "Please note", "simply", "it's easy": Google developer documentation style guide, tone page, 2026-05-27.

## Channels

### LinkedIn (low to medium)

- Entrepreneur, 2026-05-19 (real-use, news): LinkedIn said it is cutting the reach of generic AI-written posts and comments, using classifiers trained on posts its editors labeled generic or original. For comments it also looks at posting volume. Generic text can cost reach, not only trust.
- No source measured which LinkedIn tells matter most. The rest of the page is inference.

### X (medium for the rules, low for ranking)

- X platform manipulation and spam policy (official, March 2023): bans "bulk, aggressive, high-volume unsolicited replies, mentions, or Direct Messages", "repeatedly posting identical or nearly identical Posts", and "aggressively or automatically engaging with Posts to drive traffic or attention". It does not mention AI.
- PiunikaWeb, 2026-02-24 (real-use): since 2026-02-23 the X API allows a programmatic reply only when the original author mentions or quotes the account.
- xai-org/x-algorithm README (official, direction only): the feed predicts what each viewer will do with a post, and negative actions (not interested, mute, block, report) count against it. No published rule on length or links.
- Simon Willison, 2026-02-23 (real-use): AI "reply guy" tools post "generic, banal commentary slop", often ending in a question "to drive engagement".
- Techweez, 2026-09-03, citing X's product head (real-use, numbers unaudited): AI replies are "polished, agreeable comments that say very little". X says it removed more than 1.7 million bot accounts since January and 42,000 in July. The article also warns that careful human writing can be mistaken for bot output.

### Email (medium for plain-language rules, low for reader reaction)

- Australian Government Style Manual, "Emails and letters", 2024-12-20 (official): keep the email as short as possible, one idea per paragraph, "write only what the recipient needs to know", state the main idea at the start, make the subject line "sum up the purpose", no emoji in formal mail, link a phrase rather than pasting a raw URL.
- Mailchimp, "Finding the Right Email Tone", 2024-11-26, and Content Style Guide, 2023 (official company content): avoid excessive exclamation marks, slang and corporate-speak; clarity over entertainment; no "fluffy metaphors".
- GOV.UK A to Z style guide (official): no need for "please" or "please note"; use bold sparingly.
- Jakesch et al., CHI 2019 (research, old): in three experiments with 286 to 527 US participants, people who suspected or were told that AI wrote a host profile trusted that host less, but only when they saw a mix of profiles. One context, perceived rather than real AI authorship, no behavior measured.
- Instiller, 2023-07-03 (vendor study, low to medium): of 510 UK participants, about half could not tell AI marketing email from human.
- Hunter, a cold-email vendor (low): 47% of sender respondents said they would be less likely to reply to an AI-written email. Stated intent, no sample size.
- No source measured real reply rates with and without AI-sounding copy.

### Website copy (medium for promotional language)

- Nielsen Norman Group, Morkes and Nielsen, 1997 and 1998 (research, old, small samples): in a test with 51 users, objective language scored 27% higher on usability than a promotional control; concise scored 58% higher, scannable 47%, and all three together 124%. A second test with 21 technical users found a rewrite without buzzwords and unsupported claims scored 159% higher. The article also warns that puns are risky for international readers.
- Mailchimp, 2024-11-26 (official): "BUY NOW!" versus "Discover member-exclusive pricing through Friday" as overselling versus clear.
- GOV.UK (official): "Plain English is mandatory for all of GOV.UK", with a list of buzzwords to avoid.

### Docs and README (high; three official guides agree)

- Google developer documentation style guide, tone page, 2026-05-27 (official): avoid buzzwords, "please note", "at this time", choppy or long-winded sentences, starting every sentence the same way, exclamation marks, "let's", "simply", "it's easy" or "quickly" in a procedure, and clichés. "Please" in instructions is overdoing politeness.
- Digital.gov plain language guide, 2025-09 (official): "to" for "in order to", "can" for "is able to"; avoid hidden verbs, "and/or", "e.g." and "i.e.".
- GOV.UK (official): no "in order to"; check sentences over 25 words; avoid "e.g.", "i.e." and "etc".

### Slack and chat (medium for etiquette, low for AI-specific tells)

No source discusses AI-written chat messages, so the AI-specific items are inference.

- Slack, "Slack etiquette", 2025-03-21 (official): never send a message that is only "hey"; send one complete message rather than several; use threads; use emoji reactions instead of "I agree"; keep @username for specific or urgent requests.
- Slack, "Designing and formatting messages in Slack", 2025-08-05 (official, product marketing): bullets, bold titles and a few emoji suit longer messages such as announcements; formatting need not be the focus of every message.
- Equal Experts public Slack guide, CC-BY-SA-4.0 (real-use): "Respect the amount of information anyone can tolerate reading." Prefer a thread in large channels, link to a message instead of copying it, use @channel and @here only for high-priority items.
- Grammarly, 2024-01-29, and Slab, 2020-03-04 (third party, opinion, low): combine follow-ups, use threads, @here and @channel only for urgent items.

### Padding (medium for the idea, low for the test)

- Australian Style Manual, "Emails and letters", 2024-12-20 (official, already listed under email): "write only what the recipient needs to know", state the main idea first.
- HBR, 2025-09-22 (real-use, already listed above): "workslop", content that "appears polished but lacks real substance".
- hardikpandya/stop-slop SKILL.md, read 2026-11-25 (real-use): cuts filler phrases and scores "Density: anything cuttable?". It works at phrase level. We found no rule in it that keeps a long text whose paragraphs all carry something.
- The test "what would the reader lose if this were cut" and the rule that length alone is not a tell are inference.

### Tickets and issue comments (low, all inference)

No source measured AI tells in tickets, so the whole page is inference. It checks for these problems: a result stated with nothing behind it, a missing way to reproduce a bug, criteria nobody can check, and several questions in one comment. The "leave alone" list exists because the "same shape everywhere" rule would otherwise flag normal lists and tables.

### Proposals (low, all inference)

One LinkedIn post (November 2026, author unknown, not linked) listed twelve signs that a proposal was written by AI. It is a list of ideas, not evidence, and its wording is not copied. Seven of the twelve were already in the skill: vague wording, rotating names, regular rhythm, generic text, unsourced figures, equal section lengths and claims about the client. Five are new on the proposals page: the client's problem repeated in longer words, a scope with no exclusions, a timeline with no dates, next steps with no person or date, and spelling that differs from the reader's. The swap test is a new way to check the generic-text sign. All of it is a practitioner's opinion until a study says otherwise.

## German

Sources for the pages in `references/de/`. Checked 2026-11-29. Every source below was opened and read for this section. Duden is a dictionary publisher, not a public body. It is labeled official here because German writers use it as the reference.

### AI tells in German text (medium for the shared patterns, low for German-only items)

- German Wikipedia, "Wikipedia:Anzeichen für KI-generierte Inhalte", last edited 2026-11-19 (real-use, medium): it began as a translation of the English page as of 2025-09-09 and has since been adapted. It lists »nicht nur …, sondern auch«, the rule of three as »sowohl … als auch … und«, Partizip-I tails such as »hervorhebend« and »widerspiegelnd«, »unterstreicht seine Bedeutung«, »Wendepunkt«, »darüber hinaus«, »es ist wichtig zu beachten«, »zusammenfassend« and a closing »Fazit«, challenge sections (»steht vor mehreren Herausforderungen«), vague authorities, emoji on headings and bullets, and chatbot phrases such as »Ich hoffe, das hilft« and »Ich hoffe, diese Nachricht erreicht Sie wohlauf«. It calls these phrases "direkte Übersetzungen englischer KI-Phrasen". Dashes are a weak sign, "nur zusammen mit weiteren Hinweisen wirklich aussagekräftig". It supports German patterns 1, 2, 4, 5, 7, 9, 12, 13 and 15.
- The talk page of that article (real-use, counterpoint): on 2026-10-29 one editor called »nicht nur, sondern auch«, »außerdem«, vague experts, promotional language and dashes worthless for Wikipedia work, because people write them too and readers cannot spot them. On 2026-04-12 another editor called the dash "ein eher schwaches" sign. This backs the rule that one tell proves nothing.
- Irrgang et al., KONVENS 2024, September 2024 (research, older models): a detector study on German news, science abstracts, Wikipedia, literature and blog comments. Foreign words such as "including" and "explores" were "a recurrent feature" of the generated text. Interjections were the only part of speech that leaned human. The generators were Llama 2, GPT-3.5 and Mistral 7B variants, asked to continue a human text. Supports pattern 19 (English words left in) and the rule to keep the writer's register.
- Urchs et al., arXiv 2310.03031, v3 2024-05-13 (research, GPT-3.5 only, qualitative): ChatGPT rendered English "they" with the German third person plural, "resulting in an incorrect sentence", and invented »Experte:r«. The prompts were university communications tasks. Supports the singular-»sie« example in pattern 19.
- Sommer, Karl and Matthes, NeurIPS 2026, WiML poster (research, abstract only): 14 models, 96 questions. With no language cue, the models gave the English answer to 13.5% of German questions, more often for proverbs and pop culture. For units and conventions the German answer was more likely. Supports the »neun Leben« example in pattern 19. No full paper is public.
- Drackert, Horbach and Peters, Annual Review of Applied Linguistics, online 2025-09-11 (research, abstract only, ChatGPT 3.5 and 4): German reading texts written for a language exam needed fixes for "non-idiomatic expressions that are direct translations from English", for the frequency of nominalizations and for passives. The full text is paywalled, and the abstract does not say which way the nominalization count went.
- Valentini et al., arXiv 2608.17399, 2026-08-18, COLM 2026 (research, small human sample): a classifier scored 60.2% of German Gemini 2.0 Flash output and 37.6% of Llama 3.3 output as translated. The one native German annotator, an author of the paper, flagged none of the Gemini samples. Across German and Spanish, most annotator reasons "cited unusual words or word combinations". The texts imitated European Parliament speeches.
- t3n, Marvin Fuhrmann, 2026-08-14 (real-use, low, no sources cited): AI text lacks slang and dialect, uses many dashes, and repeats »auf das nächste Level heben«, »revolutionieren« and »umfassend«.
- Universität Konstanz writing centre, "Typische Schwächen KI-generierter Texte", August 2024, one author (real-use, low, student papers only): unusual adjectives, exaggeration, and a paragraph that seems to end the text before a new idea starts.

### English showing through (medium for "follows English", low for calling it an AI tell)

- Duden, entry "Sinn" (official): »etwas macht Sinn« is "umgangssprachlich", "nach englisch something makes sense".
- Duden, entry "Ende" (official): »am Ende des Tages« is a "Lehnübersetzung von englisch at the end of the day". No register label.
- Duden Sprachratgeber, "„in“ vor Jahreszahlen" (official): »in« before a year comes from English, and "dieser Anglizismus [wird] nicht allgemein akzeptiert". Standard German uses the bare year or »im Jahre«.
- Duden, entry "adressieren" (official): meaning 4.2 is »ein Problem adressieren«, with no English or register label. Duden treats it as ordinary German, so it is not on the German word list.
- Bavarian Ministry of the Interior, "Freundlich, korrekt und klar: Bürgernahe Sprache in der Verwaltung", about 2008 (official): warns of "oft unnötigen englischsprachigen Begriffen" in letters to citizens.
- »Fühlen Sie sich frei« as a calque, »Zögern Sie nicht« as normal business German, and »Ich freue mich, Ihnen mitteilen zu dürfen« as an old German formula: inference.

### Dashes and quote marks (high)

- Rat für deutsche Rechtschreibung, Amtliches Regelwerk 2024, § 77 (official): every example sets an aside with a spaced en dash, such as »Eines Tages – es war mitten im Sommer – hagelte es.« The rule text does not name the character.
- Duden, Rechtschreibregeln D 43 to D 45 (official): the same uses. Commas or brackets can often replace paired dashes, "mit etwas anderer stilistischer Wirkung". Supports the fix in "Dashes in German".
- Swiss Federal Chancellery, Schreibweisungen, 2nd edition 2013, corrected 2015 (official): the Gedankenstrich is the Halbgeviertstrich, the en dash, with a space on each side when it sets off an addition. A comma can replace it. In money amounts the Geviertstrich, the em dash, is not allowed. Swiss federal text uses «…», and the form usual in Germany, »…«, is not allowed there.
- Universität Passau, DIN 5008 summary, 2018-07-17 (official, a university's summary of the standard): "Der Gedankenstrich wird mit einem Halbgeviertstrich dargestellt", with spaces in the examples.
- Duden D 5 to D 12 and Regelwerk § 79 (official): the examples use „…“. Duden adds that other forms are common in word processing, without naming them.
- No source we opened says outright that "…" or “…” is wrong in German. That part of pattern 21 rests on the examples above. Straight quotes are what a keyboard types, so pattern 21 counts them only in website copy, docs and proposals.

### Numbers (high for Germany, with a Swiss exception)

- Universität Passau, DIN 5008 summary, 2018 (official): decimal comma, digits grouped in threes with a space, and money grouped with points, as in »1.365,35 Euro«.
- Swiss Schreibweisungen, 2013/2015 (official): decimal comma in general (»88,5 m«), but a decimal point in money amounts, euros included: »€ 64.15«, with »€ 64,15« marked wrong. Thousands take a fixed space, and grouping with points or commas is "nicht korrekt". So »1,500.00 €« is wrong in both countries, but a decimal point in a Swiss price is correct. Pattern 21 says so, and case d20 tests it.

### Headings (high)

- Amtliches Regelwerk 2024, § 53 (official): the first word of a heading or title is capitalised. The examples keep other words in normal case: »Der kaukasische Kreidekreis«, »Kleines Wörterbuch der Stilkunde«. Supports the Title Case item in pattern 21.

### Swiss spelling (high)

- Swiss Federal Chancellery, Leitfaden zur deutschen Rechtschreibung, 4th edition 2017 (official): ß has not been written in Switzerland since the 1970s. "Man schreibt stattdessen Doppel-s."
- Amtliches Regelwerk 2024, § 25 E2 (official): "In der Schweiz und in Liechtenstein kann immer ss geschrieben werden". The shared rules allow ss there. The Swiss federal guide makes it the rule.

### du and Sie (medium for Sie in letters, low for channel defaults, inference for the mix rule)

- Bavarian Ministry of the Interior, about 2008 (official): letters to citizens address the reader personally, in the "Sie-Stil".
- Passauer Neue Presse, 2020-09-02, quoting the Gesellschaft für deutsche Sprache (real-use): du is the convention on social media and is spreading in advertising. At work, Sie is the safer choice.
- That du and Sie must not be mixed in one text, and the default for each channel: inference. No guide we opened says either directly.

### Gender forms (high for the Rat's position, medium for neutral forms)

- Rat für deutsche Rechtschreibung, press releases of 2021-03-26 and 2023-12-15 (official): the Rat did not recommend adding the asterisk, underscore, colon or other signs inside words to the official rules (decisions of 2021 and 2023-07-14). Its criteria: gender-fair text should be correct, understandable, readable, readable aloud, legally clear and learnable.
- Amtliches Regelwerk 2024, section on special characters (official): these signs "gehören nicht zum Kernbestand der deutschen Orthografie", can cause unsolved grammar problems, and the Rat is still observing them.
- Swiss Federal Chancellery, Weisung of 2021-06-15 (official): no Genderstern or similar signs in federal text. Use pair forms, gender-abstract forms (»versicherte Person«), gender-neutral forms (»Versicherte«) or rewording. The text must read naturally: not »Leitung« for »Leiterin oder Leiter«. Supports the channel note that »eine Erzieherin oder ein Erzieher« does not become »das Team«.
- Canton of Bern, Leitfaden Sprachliche Gleichbehandlung, 2025 (official, a counterpoint): gender signs are not allowed in official texts. Switching between male and female forms is to be avoided. Present participles are to be used sparingly, and »Mitarbeitende« "ist sprachlich nicht korrekt, obschon es häufig verwendet wird". The skill still treats »Mitarbeitende« as a normal neutral form, as the Duden handbook below does with participle plurals. One canton's house style is not a general tell.
- Bavarian Ministry of the Interior, about 2008 (official): do not use pair forms and generic masculine plurals side by side in one document. Pair forms mixed with neutral forms are fine. Supports the rule that different strategies for different nouns are not a mix.
- Duden, Handbuch geschlechtergerechte Sprache, 2nd edition 2022, table of contents only (official): lists participle plurals (»Studierende«), neutral nouns (»Person«, »Mitglied«), direct address and »Alle, die …« as strategies.
- That two marking styles (»:innen« and »*innen«) in one text are a mix: inference, extended from the Bavarian and Bern consistency rules.

### Paarformeln (low, all inference)

No source we found treats near-synonym pairs such as »schnell und einfach« as filler or as an AI tell. The Bavarian guide asks writers to avoid "Verdoppelungen und Wiederholungen", but its examples are pleonasms such as »ursächlicher Kausalzusammenhang«, not word pairs. The Konstanz handout's "Doppelungen" are repeated sentence structure. Item 22 is a judgment.

### German word list (low, mostly inference)

No study has counted German AI words. German Wikipedia names »darüber hinaus«, »unterstreicht seine Bedeutung«, »Wendepunkt« and »es ist wichtig zu beachten«. t3n names »auf das nächste Level heben«, »revolutionieren« and »umfassend« without a source. Duden backs »macht Sinn« and »in« before a year as English-derived. It treats »adressieren« as ordinary German, so that word was taken off the list. The rest of the German list is inference.

### Limits

The German studies use older models (Irrgang: Llama 2, GPT-3.5, Mistral 7B. Urchs: GPT-3.5), or we could read only the abstract (Sommer, Drackert). Valentini rests on one annotator per language who also wrote the paper. The t3n piece cites no German data. The Swiss rules bind federal and Bern cantonal texts only, and the Bavarian guide is about 18 years old.

## AI detectors

The skill never judges who wrote a text. Liang et al., arXiv 2304.02819 (research): seven detectors flagged 61.22% of TOEFL essays by non-native English writers as AI, though people wrote them.

## Limits

Email and Slack rest on thin evidence. The X and LinkedIn pages lean on news reports, and X's bot-removal numbers were not audited. The NN/g studies are from the 1990s and small. The skill is tested on invented inputs only.

## Prior work

We read [blader/humanizer](https://github.com/blader/humanizer) and [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) and wrote our lists fresh. On 2026-11-25 we also saw two skills on GitHub: the ticket-authoring skill by rampstackco and the upwork-proposal-writing-skill by fahadqaseem. We read only their titles and descriptions. They teach how to write a ticket or a proposal. This skill only lists what not to do and does not teach a structure.
