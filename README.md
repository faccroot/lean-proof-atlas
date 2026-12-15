# Lean Proof Atlas

**What can we recover from a proof after its names disappear?**

We took the rational abc and extended Riemann hypothesis proofs, hid their opaque declaration names, and tried to match the same mathematics across both projects. The most interesting result came from a pair the name test marked wrong.

The abc proof calls a lemma ending in `w702102`. The ERH proof calls one ending in `w601343`. Both control the cost of rounding a Gaussian threshold. Their exported types match and each occurs once in the corresponding candidate set. One proof puts a bound inside a larger calculation. The other makes it a separate lemma.

That observation led to a paper derivation reducing the sufficient coefficient in **one integrated estimate** from 31.1904 to 1.8138. The derivation still needs a Lean check. The final abc and ERH statements are unchanged.

## First results · 14 December 2026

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

## The public corpus

[Andrew Sutherland’s verification records](https://math.mit.edu/~drew/alpoge-anon-claude/) cover 41 statements from Alpöge, an anonymous collaborator and Claude. This independent analysis uses the [original archives](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and the published proof exports. Verification credit belongs to the original checkers. We are reporting an exploratory decoding experiment.

See also [Cinna Davis and GPT Astra’s reading edition](https://github.com/1337isnot1337/alpoge-lean-deobfuscated) and [Deicyde’s source mirror](https://github.com/Deicyde/alpoge-dec14). The reading edition proposes mathematical names and explanations. Here we measure where independently observable structure suffices to recover a correspondence and keep track of the unresolved cases.
