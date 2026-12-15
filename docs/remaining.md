# How much decoding remains?

The useful denominator changes with the question. Applying a theorem requires its exact proposition and a compatible environment. Understanding the argument requires the mathematical roles of the intermediate steps. The first task can succeed while most of the second remains open.

## What can a reader do today?

| Goal | Covered | Remaining |
|---|---|---|
| Find the theorem for a published target | 59 bindings across 56 wrappers | All 41 statements have routes. Nine span multiple projects. |
| Predict a direct public definition equality after hiding the wrapper | 437 of 437 on the development set | A prospective test on new data. Twelve statements have no examples of this equality form. |
| Trace actual proof dependencies | Two hash-checked exports | 54 exports, about 187,299 MB in the upstream uncompressed size fields. |
| Compile downstream applications in this project | 53 project/statement examples generated | All 53 builds and nine cross-project integrations remain unverified here. |
| Explain the arguments | [Three interpretations to test](review.md) and [one mathematical case study](entropy.md) | No reliable fraction of mathematical understanding has been measured. |

## A source budget for the 41 statements

We scanned the internal source trees of all 15 projects. A masked declaration here has a final name component matching `[vw]` followed by six digits. We count named definitions, abbreviations, theorems, lemmas, structures, inductives and classes picked up by the source scanner. This misses some Lean syntax, includes private helpers, and excludes local variables, fields and anonymous instances. These are exact counts for that scanner and input snapshot.

| Unit | Masked declaration occurrences |
|---|---:|
| All internal modules, counting every project copy | 1,097,586 |
| Same scope after identical module files are counted once by SHA-256 | 385,871 |
| Files reachable via imports from the 56 wrappers, deduplicated by file SHA-256 | 385,398 |
| In files imported for just one of the 41 statements | 83,429 |
| In files imported for at least two statements | 301,969 |

The [wrapper table](../evidence/closures.tsv) follows internal imports, including `import all`. The [statement table](../evidence/workload.tsv) pools the wrappers of each statement and counts identical files once. The scanner found no missing project-local `P.` or `Statements.` imports. Importing a module can bring thousands of unused declarations into scope. Even byte-identical files can elaborate differently if their imported environments differ. Use the counts to plan source reading. Use the term graphs for dependency claims.

The individual statement totals sum to **2,370,278** occurrences. Reading each distinct file once across all statements reduces that count by a factor of **6.15**. The gain in human effort depends on how much interpretation transfers.

The `marginal` column shows how many more masked declarations enter the union at each step if we always choose the statement that brings in the most new material. Ties are broken alphabetically. This greedy order reaches 56.3% in two steps, 77.8% in six and 90.1% in ten. It maximizes additional source coverage per step. It does not optimize for reading time or mathematical significance.

For example, rational abc has 32,968 masked occurrences in its internal import closure. All those files containing masked declarations also appear in other statements’ imports. That says nothing about whether the final abc argument follows from those other results.

## Resolving the 20 ambiguous definitions

The [first experiment](methods.md) left multiple candidates for 20 of 437 public equality occurrences. The [new predictions](../evidence/context_changes.tsv) include the original alternatives, selected names, source labels and evidence.

1. Use earlier singletons to record how a declared name is rendered when referenced in a different expression. Check both ends of a reference. A unanimous declared component gets priority when indirect evidence conflicts.
2. Test namespace prefixes and whether the candidate occurs in a module already used by a matched peer. Combine compatible constraints, retaining alternatives on disagreement.
3. In a separate pass allow a public suffix such as `AbelianSetting.Ground` to borrow a unanimous mapping from other statements. This uses stable opaque addresses across related projects.

The within-statement pass resolves 17 of 20. The three remaining cases are `Algebraic`, `Ground` and `specMap` in the torsion problem. Cross-statement evidence resolves all three. We inspected failures during development, including the conflict over `vojtaConst`. The program writes predictions before joining wrapper labels for scoring. This is a fitted result on correlated code. It does not estimate future accuracy. The ground truth for every one of these correspondences was always visible in the original wrappers.

## Does neighboring syntax help in other projects?

We separately tested an order-sensitive decoder. It masks identifier spellings, preserves repeated-token patterns, and tries unique matches of the scanned body, then the header, then the header together with nearby headers from the same file. A header is the scanner text before the first `:=`. Immediate neighbors are tried before a wider window. Source ordering is an extra signal here. File names, absolute line numbers and original declaration names are excluded from the matching features. The control permutes the right-hand neighborhood descriptors while preserving each declaration’s own header and body.

| Project pair | Same hidden names recovered | Common names | Recall | Precision by name | Control hits |
|---|---:|---:|---:|---:|---:|
| 03 and 08 | 41,862 | 43,242 | 96.81% | 99.25% | 39,975 |
| 01 and 05 | 41,856 | 43,549 | 96.11% | 95.28% | 39,722 |
| 11 and zeros | 24,284 | 24,715 | 98.26% | 99.47% | 22,176 |

These [source comparisons](../evidence/source_pairs.json) use the whole internal `P.` trees, limited to scanned masked definitions, abbreviations, lemmas and theorems with unambiguous source addresses in each project. They test a separate decoder on related developments. They are not independent replications of the 437-equality result. A correct address alone does not establish semantic equivalence.

## What is left in the abc and ERH graph benchmark?

We kept the original graph predictions fixed. Next we restricted the source matcher to eligible declarations in each proof export. Within each project we use the local declaration name to attach its own source, then discard spelling for matching. We accept a proposed pair only when neither endpoint has a partner. The last pass handles projections generated from structures and classes. Those often have no standalone theorem header. It pairs a field by the identifier-erased syntax of its parent and its token position inside that parent. We use only keys that are unique on both sides.

| Pass | Added pairs | Added same-name hits | Still missed out of 20,278 |
|---|---:|---:|---:|
| [Original graph](../evidence/refinement.tsv) | 19,567 | 19,523 | 755 |
| [Masked source and local context](../evidence/added.tsv) | 616 | 585 | 170 |
| [Structure and class fields](../evidence/fields.tsv) | 122 | 122 | 48 |

**20,230 / 20,278** common hidden names recovered, or **99.76% recall**. Of the 20,305 pairs, 75 disagree by name, for **99.63% precision by name**. The added source pass alone made 31 different-name proposals alongside 585 hits. The original type audit has not been extended to every new pair. In particular, the count 20,230 also occurs in the older type audit for an unrelated comparison. The sets need not coincide.

The [48 residual names](../evidence/remaining.tsv) break down into 19 for which at least one endpoint is already paired to a different name and 29 unassigned on both sides. These are missed reference labels. The 75 disagreements and 48 misses are overlapping diagnostics, so adding them would double-count some cases. Forty-two misses lie under `w357961`. The [intermediate table](../evidence/outstanding.tsv) explains why a search limited to standalone definitions had stalled.

This experiment was adapted after studying failures. The source and graph channels can rely on shared development history, including the order of declarations. Calling these hits recovered *names* means the decoder paired identical masked addresses when the labels were revealed. It did not discover the names the original authors used before renaming. A disagreement can even be mathematically productive, as in the [entropy example](entropy.md).

## Reproduction

Run `python3 -m unittest discover` in the repository for the offline checks. To rebuild from source, first run [the original replay](methods.md). From the fresh run directory, with the repository one level above it, use the commands below. Use a fresh directory for each inventory as the SQLite tables are created once.

```sh
python3 ../contexts.py
python3 ../scope.py
python3 ../workload.py ../proofs.json
python3 ../neighborhood.py
python3 ../neighborhood.py combine
python3 ../fields.py
```

The source census uses only the released archives. The combined experiment also needs the abc and ERH graph files and the original prediction table. No private corpus is needed to reproduce these results.
