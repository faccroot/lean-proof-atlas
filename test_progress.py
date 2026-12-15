"""Offline audit of extended results. Run python3 -m unittest discover."""
import collections
import json
import unittest
from pathlib import Path

from atlas import table
from neighborhood import align

E = Path("evidence")


class ProgressTest(unittest.TestCase):
    def test_context_changes(self):
        before = table(E / "interface.tsv")
        changed = table(E / "context_changes.tsv")
        pending = collections.Counter((r["project"], r["public"], r["target"], r["joint_candidates"])
                                      for r in before if int(r["joint_size"]) > 1)
        actual = collections.Counter((r["project"], r["public"], r["observed"], r["initial"])
                                     for r in changed)
        self.assertEqual(pending, actual)
        self.assertEqual(len(changed), 20)
        self.assertEqual(sum(r["within_statement"] == r["observed"] for r in changed), 17)
        for r in changed:
            self.assertEqual(r["prediction"], r["observed"])
            self.assertIn(r["prediction"], r["initial"].split(","))
            self.assertIn(r["prediction"], r["within_statement"].split(","))
            self.assertTrue(json.loads(r["evidence"]))

    def test_import_budget(self):
        scope = json.loads((E / "scope.json").read_text())
        costs = table(E / "workload.tsv")
        closures = table(E / "closures.tsv")
        roots = table(E / "roots.tsv")
        self.assertEqual(scope["missing_P"], [])
        self.assertEqual(len(closures), 56)
        self.assertEqual({(r["project"], r["module"]) for r in closures},
                         {(r["project"], r["module"]) for r in roots})
        self.assertEqual(len(costs), 41)
        self.assertEqual({r["statement"] for r in costs}, {r["statement"] for r in roots})
        self.assertEqual(sum(int(r["exclusive"]) for r in costs), 83429)
        self.assertEqual(sum(int(r["masked"]) for r in costs), 2370278)
        cumulative = 0
        for i, r in enumerate(costs, 1):
            self.assertEqual(i, int(r["step"]))
            self.assertLessEqual(int(r["exclusive"]), int(r["marginal"]))
            self.assertLessEqual(int(r["marginal"]), int(r["masked"]))
            cumulative += int(r["marginal"])
            self.assertEqual(cumulative, int(r["cumulative"]))
        self.assertEqual(cumulative, scope["closure_distinct_file_masked"])
        self.assertEqual(sum(row[2] for row in scope["kinds"]), scope["occurrences"][0][1])

    def test_symmetric_context_abstains(self):
        row = ("q", "b", "same", "same", "", "")
        self.assertEqual(align([row, row], [row, row]), {})
        other = ("q", "b", "changed", "same", "", "")
        self.assertEqual({i: j for i, (j, _) in align([row, other], [other, row]).items()}, {0: 1, 1: 0})

    def test_retrieval_summary(self):
        for test in json.loads((E / "source_pairs.json").read_text()):
            a, b = test["actual"], test["control"]
            self.assertEqual(a["common_names"], b["common_names"])
            for row in [a, b]:
                self.assertEqual(sum(row["recovered_by_stage"].values()), row["same"])
                self.assertLessEqual(row["same"], row["proposals"])
                self.assertAlmostEqual(row["precision"], row["same"] / row["proposals"], places=6)
                self.assertAlmostEqual(row["recall"], row["same"] / row["common_names"], places=6)
            self.assertGreater(a["same"], b["same"])

    def test_joint_recovery(self):
        original = table(E / 'refinement.tsv')
        source = table(E / 'added.tsv')
        fields = table(E / 'fields.tsv')
        interim = table(E / 'outstanding.tsv')
        remaining = table(E / 'remaining.tsv')
        summary = json.loads((E / 'field_stats.json').read_text())
        step = json.loads((E / 'combined.json').read_text())
        baseline = json.loads((E / 'refinement.json').read_text())
        rows = original + source + fields
        for key in ('abc', 'erh'):
            self.assertEqual(len(set(r[key] for r in rows)), len(rows))
        self.assertEqual(len(rows), summary['total_proposed'])
        self.assertEqual(len(source), step['additional'])
        self.assertEqual(len(fields), summary['proposals'])
        self.assertEqual(sum(r['abc'] == r['erh'] for r in source), step['additional_same'])
        self.assertEqual({r['hidden_name'] for r in interim} - {r['abc'] for r in fields},
                         {r['hidden_name'] for r in remaining})
        self.assertEqual(len(interim), step['missed'])
        self.assertEqual(collections.Counter(r['outcome'] for r in interim), step['residual'])
        self.assertEqual(len({r['hidden_name'] for r in remaining}), summary['remaining'])
        correct = {r['abc'] for r in rows if r['abc'] == r['erh']}
        self.assertEqual(len(correct), summary['total_same'])
        self.assertEqual(len(correct) + len(remaining), baseline['identical_names'])
        self.assertEqual(len(correct), 20230)
        assigned = {r[k] for r in rows for k in ['abc', 'erh']}
        for r in remaining:
            self.assertNotIn(r['hidden_name'], correct)
            self.assertEqual(r['hidden_name'] in assigned, r['outcome'] == 'conflicting_partner')
        self.assertEqual(sum(r['outcome'] == 'conflicting_partner' for r in remaining), 19)
        self.assertEqual(sum(r['outcome'] == 'unassigned' for r in remaining), 29)
