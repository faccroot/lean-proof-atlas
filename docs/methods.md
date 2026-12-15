# Zator · Decoding Lean after identifier erasure

14 December 2026 · Research software and observations

Run `python3 explorer.py` from the repository root, then open Zator_Lean_Explorer.html offline to search the two result tables. [The entropy note](entropy.md) proves the local estimate recovered from a disagreement. All reported numbers use the released files. No synthetic proof corpus is substituted.

## What is being recovered?

1. Given readable public definitions, find their internal counterparts without the wrapper that states the correspondence.
2. Given two independently shuffled graphs of actual exported proof dependencies, infer which declarations correspond while project names are masked. Compare predictions against the names revealed after decoding.
3. Compare the syntax of the exported types separately. Read proofs behind apparently incorrect alignments to look for useful substitutions.

The common identifiers are a measurable label, not a semantic oracle. The two proof developments reuse substantial material. This experiment concerns a shared code base and cannot estimate performance on independently authored mathematics. It recovers correspondence and some mathematical roles. Historical author names, motives, and the correctness of the formalization are outside its scope.

## Inputs and integrity

[MIT verification index](https://math.mit.edu/~drew/alpoge-anon-claude/) · [14 source archives](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) · [published checksums](https://math.mit.edu/~drew/alpoge-anon-claude/source/tarballs.sha256) · [abc export](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html) · [ERH export](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html)

All source archives and both uncompressed lean4export 3.1.0 streams matched their published SHA-256 values. The inventory covers every .lean member in the project src trees, including main, statement and wrapper files. It counts 100,481 occurrences in 15 projects and 39,600 distinct byte hashes. This raw count has a different definition from the 100,327 modules on MIT’s verification page. Each export includes Mathlib. The parser traversed 35,730,400 abc expression records and 48,037,809 ERH records, then reached 134,221 and 149,874 declarations respectively by following type and value references. Neither traversal had an unresolved reference. These are graph observations, not a new Lean kernel run.

## Experiment A · Public definitions

A source scanner extracts the definitions in public statement modules and searches definitions, structures, classes, inductives and abbreviations in that project outside Statements and Main. It treats identifiers as erasures, retaining syntax, numerals, a small fixed vocabulary and repetition patterns. Unambiguous peer matches within the same statement provide scope and reference constraints. The decoder serializes predictions before scoring against direct public-to-root equality patterns from 43 wrappers. Some of the wrappers were inspected before design. This is an exploratory, programmatically masked test. The scorer covers that equality form only. The source scanner is a heuristic, with no claim of general Lean parsing.

| Scoring unit | Total | Structure alone | With peer constraints | Ambiguous | Unique wrong |
|---|---:|---:|---:|---:|---:|
| Equality occurrences | 437 | 384 | 417 | 20 | 0 |
| Distinct public and internal pairs | 416 | 366 | 397 | 19 | 0 |
| Distinct internal names | 325 | 296 | 315 | 10 | 0 |
| Distinct masked internal names with a changed final component | 316 | 287 | 306 | 10 | 0 |

Deduplication takes the first occurrence ordered by project and wrapper. These are correlated data, often copies of definitions. The interface trial's coverage does not apply to unlabeled lemmas. For rational abc three definitions are already unique. Two different towers share a structural pattern, and context selects w351061.w719260.

### Erasure and correction

The additional trial groups by project and known body token length. Every eligible position supplies a descriptor consisting of the position and the anonymized symbol. The code uses the BLAKE2b double-hash construction in the standalone Zatocoding experiment in [erasure.py](../erasure.py) with 64 bits and three positions per descriptor. It superimposes descriptors, applies subset containment and audits every surviving candidate against the original coordinates. The implementation is self-contained. The prefilter and the graph alignment are separate experiments.

| Coordinates retained | Mean number uniquely resolved out of 325 | Spurious signature matches removed across 12 seeds |
|---:|---:|---:|
| 0 | 0 | 0 |
| 2 | 118 | 315 |
| 4 | 240.25 | 157 |
| 8 | 285.42 | 39 |

The first k positions of a seeded permutation are used, capped at body length. With all coordinates available, 296 are isolated. For 282 the minimum Hamming distance to a different qualified name exceeds two, guaranteeing recovery after any single symbol substitution by nearest-neighbor decoding with fixed segmentation and length. For 269 that distance exceeds four. These guarantees concern the finite scanned dictionary. They exclude insertion, deletion, and mis-segmentation. Greedy selection reproduces the full candidate list in one position for 289, two for 35, and three for one. Adaptive positions require observing the query and transmitting their indices.

## Experiment B · Actual proof terms

Eligible nodes are non-private exported definitions and theorems ending in a v or w followed by six digits. We keep 25,883 abc and 28,017 ERH nodes, including 20,278 common qualified names. Each side gets its own shuffled integer IDs. The matcher never receives the original name arrays. Names containing opaque components, project module numbers or private prefixes are removed from external features. Reference sets preserve the distinction between type and value. Anonymous internal edges have four roles, according to direction and channel.

| Matching rule | Predictions | Same hidden name | Other names |
|---|---:|---:|---:|
| Unique external type and body reference sets | 7,772 | 7,724 | 48 |
| First run with body-based seeds and propagation | 17,422 | 17,355 | 67 |
| Unique external type reference sets | 12,499 | 12,478 | 21 |
| Type seeds and propagation | 19,567 | 19,523 | 44 |
| Type seeds with a vertex-permuted second adjacency graph | 12,499 | 12,478 | 21 |

The refined experiment followed inspection of the first. Its seed key is declaration kind plus the sorted external reference set of the type. Propagation requires a unique reciprocal best match, at least two shared mapped neighbor incidences, and type-key agreement. Highly prevalent clues are skipped. Claimed nodes are removed from consideration. The graph is stable after seven growing passes. Source order and filenames supply no matching features. Rewiring preserves the topology while shuffling vertex incidence relative to external descriptors. A single seeded null run is reported.

### Cross-checks and residuals

The full type audit retains declaration kind, level parameters, binder information, positions, named constants, literals, projections and universe expressions. It removes binder names and hashes the expression DAG with SHA-256. It does not unfold or identify definitionally equal terms. Public names re-enter **after** prediction for this audit.

Of the 19,567 predictions, 19,485 agree in name and type digest, 16 have different names with matching digests, 38 agree in name with different digests and 28 disagree in both. For 1,648 same-name and same-digest successes, that digest occurred more than once on at least one side. Nine of the 16 differently named matches are individually unique by type on both sides. A shared digest still requires inspecting referenced definitions.

Read evidence/different_names.json for the 16 pairs, their multiplicities and their module locations. The strongest worked case links the integrated entropy bound across two different factorizations. Evidence in abc_paths.json and erh_paths.json distinguishes type edges from proof-body edges. The 755 still-unrecovered common names, 44 name disagreements and 66 type-syntax disagreements are distinct counters.

## Running it

- Offline, Python 3.11 or later. Run `python3 verify.py` for the saved-table audit, `python3 entropy.py` to recompute numerical diagnostics, and `python3 explorer.py` to regenerate the viewer from evidence. The optional `python3 test_dom.py /path/to/chrome` checks the document with headless Chrome in a fresh profile.
- Full replay, Python 3.11 or later with curl and zstd on PATH. Run `python3 replay.py` from the repository root. An optional destination argument names a new directory. Allow about 835 MB of downloads and at least 3 GB of scratch space. orjson is optional and speeds up export parsing. No extracted Lean project code is executed.
- The original run was staged on macOS using Python 3.14 with orjson. Scripts that generated the tables and the post-run consistency checks were executed. The packaged download wrapper was assembled afterward and has not been run end to end. SHA-256 checks on compressed exports as well as decompressed bytes pin this run. Recompression by the publisher will require checking the new transport hash.
- Evidence files are text or JSON. The two benchmark TSVs reproduce the imported results byte for byte. No archive contents, uncompressed term streams, or compiled dependencies are required for offline reading.
