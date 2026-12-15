# Contributing a reading or a test

Start with the [41 questions](docs/atlas.md) or the [review queue](evidence/review_queue.tsv). A useful contribution can be as small as one counterexample to an attractive but incorrect reading of a definition.

## Annotate one exact occurrence

1. Choose one row of [anchors.tsv](evidence/anchors.tsv) or [roots.tsv](evidence/roots.tsv). Copy its `statement`, `project` and `source`. Use the **internal** identifier or theorem name as `symbol`. Keep the project qualifier even when you recognize the same spelling elsewhere.
2. Copy [algebraic.json](annotations/algebraic.json) to a new file under `annotations/`. Replace all seven fields. State a reading, a credible alternative and a concrete test that would distinguish them. For example, vary the old tuple while keeping the new coordinate transcendental. [See the worked example](docs/review.md).
3. Follow the definition and one use. Look for a hypothesis stored in a structure or passed through an instance. Include additional source links in the pull request if appropriate.
4. Run the offline checks below, then open a pull request with the annotation and updated guide. Disagreement is useful. Separate files can give competing interpretations.

```sh
python3 atlas.py build
python3 atlas.py check
python3 verify.py
python3 -m unittest -v test_atlas
```

The validator checks attribution and the structure of the note. It cannot decide its truth. Notes carry no “verified” field. A new note leaves all formal and decoding scores unchanged.

## Try a downstream proof

```sh
python3 atlas.py show SkolemProblem
python3 atlas.py probes --out probes
```

The second command writes 53 independent Lean files to a new directory. Each file targets its own original project. Build that project in an isolated environment with the original Lean 4.34.1 and Mathlib revision `d13f23b7`, then run `lake env lean /absolute/path/to/probes/project-03/SkolemProblem.lean` from the matching project root. The original project must expose its compiled modules on the Lean import path. Project-specific module names collide.

Each example checks an exact proposition. A split example takes **explicit hypotheses** for the missing components. Compiling that example alone would still leave a transport obligation. A proof that closes a split case should show how it imports or reconstructs every component in one environment. Do not substitute axioms, `sorry` or a hidden hypothesis for an unavailable term.

For a reproducible report include the upstream hashes, project, Lean and Mathlib versions, consumer file, invocation, exit status and `#print axioms` output. State what you expected to follow and where the conclusion differs from that expectation. Remove local paths and sensitive configuration. Avoid adding third-party archives and generated dependencies.

## Reproduce the comparison

`python3 collect.py` reads 56 wrapper files and 53 public definition files from the pinned source mirror and compares the results with the pinned reading edition. It checks the theorem headers, the ordered parts for indirect access, and the equality multiset against the independent archive scan. The source scanner is specialized to these files. It does not elaborate Lean.

The [additional rows](evidence/edition_delta.tsv) use the column order of [the reading edition’s index](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/data/names.tsv). Compare on `(project, public, internal)` before applying them to a newer checkout. The difference is relative to this particular table. Some of these names may already be covered elsewhere in the reading edition.
