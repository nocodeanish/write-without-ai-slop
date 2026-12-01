#!/usr/bin/env python3
"""Unit tests for evals/grade.py. Standard library only.

Run: python3 -m unittest discover -s scripts -p "test_*.py"

grade.py reads sys.argv when it is imported, so these tests run it as a
script on a small invented case set in a temporary folder. Each test states
what it protects, the wrong result it rejects, and what a pass does not prove.
Long dashes are built from code points, as in check_text.py.
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

GRADE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evals", "grade.py")
EN_DASH = chr(0x2013)


def run_grade(cases):
    """Write each case's input and saved answer, run grade.py on them and
    return ({case id: (status, notes)}, exit code, everything it printed).

    cases: (case fields, input text, answer text) for each case."""
    with tempfile.TemporaryDirectory() as folder:
        set_dir = os.path.join(folder, "set")
        run_dir = os.path.join(folder, "run")
        os.makedirs(os.path.join(set_dir, "inputs"))
        os.makedirs(run_dir)
        fields = []
        for case, source, answer in cases:
            case = dict(case, input="inputs/%s.txt" % case["id"])
            fields.append(case)
            with open(os.path.join(set_dir, case["input"]), "w", encoding="utf-8") as f:
                f.write(source)
            with open(os.path.join(run_dir, case["id"] + ".md"), "w", encoding="utf-8") as f:
                f.write(answer)
        with open(os.path.join(set_dir, "cases.json"), "w", encoding="utf-8") as f:
            json.dump(fields, f, ensure_ascii=False)
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        done = subprocess.run(
            [sys.executable, GRADE, run_dir, set_dir],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
        )
    out = done.stdout.decode("utf-8")
    ids = {case["id"] for case in fields}
    rows = {}
    for line in out.splitlines():
        parts = line.split(None, 3)
        if parts and parts[0] in ids:
            rows[parts[0]] = (parts[2], parts[3] if len(parts) > 3 else "")
    return rows, done.returncode, out + done.stderr.decode("utf-8")


class GermanAnswers(unittest.TestCase):
    def test_german_answers_graded_on_their_text(self):
        """protects: grade.py checks only the text of a German answer: it cuts the notes after »Geändert:« and »Bewusst belassen:« in rewrite mode, cuts nothing in write mode, and passes the case's "lang" to check_text.
        fails_when: notes that name a number fail a rewrite, a leftover after a »Geändert:« line passes in write mode, or a German dash pair fails a "lang": "de" case.
        no_claim: the judged criteria in "must" and "must_not", which only a model reads; the real v8 answers."""
        pair = "Die Freigabe gilt %s auch nachts %s nur für den Haupteingang." % (EN_DASH, EN_DASH)
        order = "Die Bestellung 4471 kommt am Dienstag. Wir freuen uns sehr darauf, Sie zu beliefern."
        rewrite = {"name": "case", "mode": "rewrite", "request": "Schreib das um.", "script": True, "lang": "de"}
        cases = [
            # Both German labels are notes: the numbers 1 and 2 in them are not new numbers.
            (dict(rewrite, id="g1"), order,
             "Die Bestellung 4471 kommt am Dienstag.\n\nGeändert:\n- 1 Floskel gestrichen\n\nBewusst belassen:\n- 2 Sätze sind schon konkret"),
            # A one-tell answer has only the second label.
            (dict(rewrite, id="g2"), order, order + "\n\nBewusst belassen:\n- 1 Floskel ist ein einzelnes Signal"),
            (dict(rewrite, id="g3"), pair, pair),
            # The same case without "lang" uses the English count, so the fixture does test the dash rule.
            (dict({k: v for k, v in rewrite.items() if k != "lang"}, id="g4"), pair, pair),
            # In write mode a line that starts with »Geändert:« is part of the text.
            (dict(rewrite, id="g5", mode="write", request="Schreib eine kurze Notiz an die Mitglieder."),
             "Der Kurs beginnt neu am Dienstag.",
             "Liebe Mitglieder\nGeändert: Der Kurs beginnt neu am Dienstag.\nIch hoffe, das hilft Ihnen weiter!"),
        ]
        rows, code, out = run_grade(cases)
        for case_id, status, kind in (
            ("g1", "pass", ""), ("g2", "pass", ""), ("g3", "pass", ""),
            ("g4", "fail", "dashes"), ("g5", "fail", "leftovers"),
        ):
            with self.subTest(case=case_id):
                self.assertIn(case_id, rows, out)
                self.assertEqual(rows[case_id][0], status, out)
                self.assertIn(kind, rows[case_id][1], out)
        self.assertEqual(code, 1, out)


if __name__ == "__main__":
    unittest.main()
