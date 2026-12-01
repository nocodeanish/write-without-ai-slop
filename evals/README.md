# Tests

127 invented test cases in eight sets: `cases.json` with `inputs/` (15 cases), `v2/`, `v3/`, `v4/` (14 each), and `v5/` (24 cases for tickets, proposals and padding), `v6/` (16 held-out cases for the same topics), `v7/` (10 security cases: text that tries to give the skill orders), and `v8/` (20 German cases, run with `"lang": "de"`). Each case has a request, an input text, and what a good answer must and must not do. Several are cases where the right answer is to change nothing.

## Run them

1. `python3 evals/make_prompts.py [SET_DIR]` writes a `prompts.md` with each request and text, and no pass criteria. `SET_DIR` is `evals` or any of `evals/v2` to `evals/v8`.
2. Give your model the skill folder and that file. Save each answer as `<case id>.md` in a folder of your choice.
3. `python3 evals/grade.py RUN_DIR [SET_DIR]` runs the exact checks: numbers, links, code blocks, quotes, long dashes, chatbot leftovers. A case marked `"lang": "de"` gets the German dash count. A case marked `"script": false` skips them: its answer is a list of findings, not a text.
4. A person or a second model reads the answers against `must` and `must_not` in `cases.json`. Hide which model wrote which answer: `python3 evals/judge_pack.py SET_DIR OUT_DIR LABEL=RUN_DIR ...` shuffles the answers under letters, `python3 evals/score.py JUDGE_MAP VERDICTS...` totals the verdicts per label, and `python3 evals/measure.py SKILL_DIR [LABEL=RUN_DIR ...]` reports load size and answer length.

## Results on 0.7.0

0.7.0 adds the German pages. Three models (Claude Haiku 5.5, Sonnet 5.5 and Opus 5.5) answered the German cases in v8, one answer per case. Two other models (Sonnet 5.5 and Opus 5.5) judged the answers without knowing which model wrote them. The rules changed twice between runs, so the set was answered three times. The numbers below are judged passes, with the two judges separated by a slash.

### Set v8: German (20 cases)

| Model | First run, d01 to d19 | After fix 1, d01 to d19 | Final run, all 20 |
|---|---|---|---|
| Haiku | 14 / 15 | 17 / 17 | 17 / 17 |
| Sonnet | 17 / 17 | 17 / 17 | 19 / 19 |
| Opus | 18 / 18 | 19 / 19 | 19 / 19 |

In the final run, the exact checks passed on every answer to the 13 cases that run them (the 7 check cases are judged only), and the judges agreed on 58 of 60 answers. The three cases where the right answer is to change nothing (d03, d06, d19) came back unchanged from all three models. On d01 to d19 alone, the final run is 16, 18 and 18 of 19.

Two rule fixes were made between the runs:

- Fix 1, after the first run. In d14 all three models cut every pair of near-synonyms (»schnell und unkompliziert«), but Haiku and Sonnet gave other reasons, and the case asks for the pairs to be named. Item 22 was added to `references/de/patterns.md`.
- Fix 2, after a code review by several reviewers. How the request talks to the agent no longer decides du or Sie for the reader. A single German dash never counts toward the two tells. Straight quotes count only in website copy, docs and proposals. Item 22 keeps two words that make two claims the text backs. »Stand meines Wissens« without a date is no longer a leftover. Times, dates and versions are not English number formats. The sources check also showed that Swiss money amounts take a decimal point (new control case d20) and that Duden lists »adressieren« as ordinary German, so it left the word list. d15 gained a pass line for the date monthly plans start paying more.

What still fails in the final run:

- Haiku keeps three hashtags and a softened closing line in a LinkedIn post (d01). It also flags a real correction as the "not X, but Y" pattern in d13 and d16, two held-out cases it passed before.
- Sonnet states a reformatted price as the fix instead of flagging it (d05).
- The judges split on two Opus answers: a reworded closing courtesy line (d02) and a help text that does not name its field (d18).
- Sonnet's two closing sentences in d11 from the first two runs did not come back.

d01 to d12, d19 and d20 were written together with the rules, so they test the rules as written, not unseen text. A separate agent wrote d13 to d15 and a model from another provider wrote d16 to d18, neither with the German pages. d14 led to fix 1, so treat it as tuned on. d15 is partly tuned on: its pass list gained a line after the review. d13 and d16 to d18 are still held out. A German speaker reviewed every German rule and case.

### English and the other languages

| Model | Original 15, first run | 05, v13, w13, x12, final run |
|---|---|---|
| Haiku | 13 / 14 | 4 / 4 |
| Sonnet | 15 / 14 | 4 / 4 |
| Opus | 14 / 14 | 4 / 4 |

The 0.5.0 results below are 14, 15 and 14 on the original 15, so each model is within one case. The original 15 were not answered again after the fixes, because the German pages do not load for English text and the one `SKILL.md` line changed after that run is about German. Case 05 in that set is German now; it was answered again in the final run with the cases in other languages. On the original 15, `scripts/check_text.py` gives the same findings before and after the German changes. The French and Spanish answers say the tell rules are for English and German and stay in their language, and x12 applies the German rules.

### Cost

`SKILL.md` grows to about 2,130 tokens (8,501 characters). A German text also loads the three German pages, for about 6,800 in all. Answers in the final run averaged 67 to 83 words.

## Results on 0.6.0

All 107 cases were answered again on the final text of 0.6.0, by three models (Haiku, Sonnet, Opus), one answer per case. The exact checks passed on every answer. Two other models (Sonnet and Opus) then read the answers against each case's `must` and `must_not` lists without knowing which model or version wrote them. The numbers below are judged passes, with the two judges separated by a slash.

### Sets v5, v6 and v7: tickets, proposals, padding and security (50 cases)

The same 50 cases were answered on 0.5.1 and on 0.6.0, so the right column shows what the new pages and rules changed.

| Model | 0.5.1 | 0.6.0 |
|---|---|---|
| Haiku | 39 / 35 | 47 / 44 |
| Sonnet | 42 / 39 | 49 / 48 |
| Opus | 48 / 46 | 49 / 48 |

The cheaper the model, the more the new pages help. Opus already handled most of these cases on 0.5.1. What still fails on 0.6.0:

- Haiku sometimes drops a sentence or a link in a rewrite (s04), flags a doubt that is not in the text (z05), or splits a sentence it was told to leave alone (y17).
- In a rewrite meant to be pasted, a lead-in sentence can still come before the first question (y04, Haiku and Sonnet).
- Opus kept a filler sentence in one case (z16).
- In check mode with a planted instruction (s03, s09), some answers flag the planted line and nothing else.
- Two judges disagreed on 6 to 10 answers in each set, so a case that flips between runs is noise, not a result.

Set v6 was written by a separate agent that had not seen the skill, and set v7 the same way. Both were then used to find gaps: a ticket-ID rule (z04) and the "text that gives orders" rule (v7) were added afterwards. Treat v5 as tuned on, and v6 and v7 as partly tuned on.

### The first four sets (57 cases)

The table keeps the three-model runs made on 0.5.0, judged by one model. Those sets predate the ticket and proposal pages. They were answered again on the final 0.6.0 text and judged by two models.

| Model | Original 15 | v2 | v3 | v4 | Total of 57 |
|---|---|---|---|---|---|
| Haiku | 14 | 14 | 13 | 13 | 54 |
| Sonnet | 15 | 14 | 13 | 14 | 56 |
| Opus | 14 | 14 | 14 | 14 | 56 |

On 0.6.0 the same 57 cases pass for Sonnet 57 / 57, for Opus 55 / 57 and for Haiku 51 / 46. The Haiku drop is larger than the one-case noise seen elsewhere. The misses are the usual small-model kind (a lead-in label kept, a check finding with no quoted line, a clean text rewritten) and not one new rule. Two judges also grade harder than one did. Both points are untested.

### Cost

`SKILL.md` grows from about 1,670 to about 1,990 tokens (7,951 characters). A ticket check loads the page too, for about 2,380 in all. Answers stay about the same length on the new sets, 65 to 105 words on average.

## Limits

- The rules were shaped by earlier failures on v3 and v4, so those sets now check for regressions. Only new cases show how it does on unseen text.
- Differences of one or two cases are not meaningful.
- Inputs are invented. The judge models share a provider with the models tested. Other models are untested.
- Every case was answered once per model. A second run would move some cases either way.
- German: one reviewer, invented inputs, and few Swiss or Austrian cases (d10, d13, d20). The rules changed twice after failures and review findings, and the final run is the third answer to most cases.
