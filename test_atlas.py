import unittest
from collections import Counter
from pathlib import Path

from atlas import Atlas, validate_annotation, probe
from collect import signature_line


class AtlasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = Atlas()

    def test_access(self):
        self.assertEqual(Counter(v["route"] for v in self.a.values),
                         Counter(direct=28, local=4, split=9))
        totals = dict(wrappers=56, projects=53, bindings=59, upstream_both_pass=56,
                      other_checker_limits=18, parsed=2, unique=417, occurrences=437,
                      extra=138, extra_unique=132, consumer_runs=0)
        for k, n in totals.items():
            self.assertEqual(sum(v[k] for v in self.a.values), n, k)
        self.assertEqual(sum(v["extra"] > 0 for v in self.a.values), 10)
        self.assertEqual(sum(v["occurrences"] > 0 for v in self.a.values), 29)
        self.assertEqual(len({(r["project"], r["wrapper"]) for r in self.a.anchors}), 43)

    def test_namespace_collision(self):
        hits = [r for r in self.a.roots if r["theorem"] == "w490576.w765667"]
        self.assertEqual({r["project"] for r in hits}, {"project-02", "project-13"})
        self.assertEqual(len({r["proposition"] for r in hits}), 2)

    def test_contribution_reach(self):
        self.assertEqual(Counter(r["statements"] for r in self.a.review_queue()),
                         {1: 322, 2: 51, 3: 3})

    def test_header_mismatch(self):
        with self.assertRaises(AssertionError):
            signature_line("theorem abc : A := t", "abc", "B")

    def test_annotations(self):
        _, note = self.a.annotations[0]
        validate_annotation(note, self.a.allowed)
        for update in [{"source": "https://invalid.example"}, {"project": "project-00"},
                       {"verified": True}, {"test": " "}, {"alternative": note["interpretation"]}]:
            with self.assertRaises(ValueError):
                validate_annotation({**note, **update}, self.a.allowed)

    def test_probes(self):
        files = self.a.probes()
        self.assertEqual(len(files), 53)
        self.assertEqual(sum(v.count("#print axioms ") for v in files.values()), 59)
        self.assertEqual(sum("Conditional assembly" in v for v in files.values()), 21)
        for path, v in files.items():
            self.assertNotRegex(v, r"\b(sorry|admit|axiom)\b")
            expected = {r["module"] for r in self.a.roots
                        if r["project"] == path.parent.name and r["statement"] == path.stem}
            self.assertEqual({line.split()[1] for line in v.splitlines() if line.startswith("import ")},
                             expected)
        self.assertIn("⟨w307933.w765667.1, w307933.w765667.2, h3⟩",
                      files[Path("project-05/SzpiroConjecture.lean")])
        self.assertIn("⟨w257247.w765667, w638770.w765667⟩",
                      files[Path("project-zeros/DedekindConjecture.lean")])
        with self.assertRaises(ValueError):
            probe("SkolemProblem", *self.a.rows("SkolemProblem")[:2], "project-05")


if __name__ == "__main__":
    unittest.main()
