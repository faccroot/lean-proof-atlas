# Lean Proof Atlas

[Decoding progress](docs/remaining.md) · [41 statements](docs/atlas.md) · [Review queue](evidence/review_queue.tsv) · [138 additional mappings](evidence/edition_delta.tsv) · [Reproduce](docs/methods.md) · [Contribute](CONTRIBUTING.md)

**What can we recover from a proof after its names disappear?**

We took the rational abc and extended Riemann hypothesis proofs, hid their opaque declaration names, and tried to match the same mathematics across both projects. The most interesting result came from a pair the name test marked wrong.

The abc proof calls a lemma ending in `w702102`. The ERH proof calls one ending in `w601343`. Both control the cost of rounding a Gaussian threshold. Their exported types match and each occurs once in the corresponding candidate set. One proof puts a bound inside a larger calculation. The other makes it a separate lemma.

That observation led to a [paper derivation](docs/entropy.md) reducing the sufficient coefficient in **one integrated estimate** from 31.1904 to 1.8138. The derivation still needs a Lean check. The final abc and ERH statements are unchanged.

## Decoding progress · 14 December 2026

Adding source context and field positions to the original graph alignment recovered **20,230 of 20,278 common opaque identifiers** between the two proof exports. The [48 remaining cases](evidence/remaining.tsv) include 19 conflicting assignments and 29 unassigned names. The correspondence test has 99.76% recall and 99.63% precision by hidden name. It does not measure human understanding.

Across all 41 statements, identical files account for substantial reuse. The [source workload table](evidence/workload.tsv) counts 385,398 masked declaration occurrences after deduplicating internal imports by file content. See [the full denominators, controls and limitations](docs/remaining.md).

## Original graph experiment

| Test | Result |
|---|---:|
| Qualified names shared across the two eligible declaration sets | 20,278 |
| Recovered from external type references alone | 12,478 |
| Recovered after using incoming and outgoing dependencies | 19,523 |
| Extra recoveries when the second graph was scrambled | 0 |
| Proposed pairs | 19,567 |
| Different names with the same type fingerprint | 16 |
| Same name with a different type fingerprint | 38 |

The recovery rate of 96.28% is for **correspondence between two related developments**. It measures how often we found the same hidden identifier. It says nothing about the fraction of the proofs a human can explain. A matching type fingerprint can conceal different definitions underneath a referenced constant.

## Can I use one of the proofs?

The [guide](docs/atlas.md) links every statement to its exact theorem names, source lines, published checks, compressed proof exports and reading drafts. There are 59 bindings in 56 wrappers. Our classification describes the work to write a consumer.

| Route | Statements | What to do |
|---|---:|---|
| Direct | 28 | Apply the theorem whose declared type is the full statement. |
| Local | 4 | Unfold a named part or assemble the parts in one project. |
| Split | 9 | Use an individual part now, or transport the parts into one compatible environment. |

The repository generates downstream Lean examples for all 53 project/statement combinations. **These examples have not been compiled.** We parsed two proof exports, rational abc and ERH. The other 54 have links and upstream check records. See the [per-statement data](evidence/value.tsv). A verified upstream statement, a working downstream application and a faithful mathematical explanation each require different evidence.

## What can I help decode?

We found 437 direct equalities in 43 wrappers across 29 statements. With the wrapper hidden, 417 yielded a unique correct answer and 20 retained multiple candidates. A [follow-up pass](evidence/context_changes.tsv) resolved all 20 on this development set. The [source index](evidence/anchors.tsv) gives both the actual equality and the public definition for every case.

After deduplication by project, public name and internal name, [the pinned reading index](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/data/names.tsv) accounts for 295 of our 433 keys. The [138 additional keys](evidence/edition_delta.tsv) span 10 statements. These are source correspondences. They still need mathematical context. In the masked experiment 132 of the 138 came out unique.

**A good first problem** is to explain why a bounded polynomial relation may ignore the very coordinate it appears to constrain. [Follow three shared definitions through Bombieri–Lang and Faltings](docs/review.md). Then [submit a competing reading and a separating test](CONTRIBUTING.md).

## Run locally

Python 3.11 or later suffices for the offline checks and explorer.

```sh
python3 verify.py
python3 atlas.py check
python3 -m unittest discover -v
python3 atlas.py show SkolemProblem
python3 explorer.py
```

Open `Zator_Lean_Explorer.html` locally to search the 19,567 pairs, including the 16 disagreements with matching type fingerprints. Use `python3 atlas.py probes` for the Lean examples. The [methods](docs/methods.md) give the independent download and replay commands.

## The public corpus

[Andrew Sutherland’s verification records](https://math.mit.edu/~drew/alpoge-anon-claude/) cover 41 statements from Alpöge, an anonymous collaborator and Claude. This independent analysis uses the [original archives](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and the published proof exports. Verification credit belongs to the original checkers. We are reporting an exploratory decoding experiment.

See also [the reading edition by Cinna Davis and GPT Astra](https://github.com/1337isnot1337/alpoge-lean-deobfuscated) and [Deicyde’s source mirror](https://github.com/Deicyde/alpoge-dec14). [Cinna Davis](https://itsdavis.com/) and collaborators propose mathematical names and explanations. Here we measure where independently observable structure suffices to recover a correspondence and keep track of the unresolved cases.
