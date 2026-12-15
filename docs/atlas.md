# Reuse guide for 41 statements

Click a statement to see its exact proposition, source, reading draft, verification record and review question. The [machine-readable table](../evidence/value.tsv) also records auxiliary checker limits and the number of shared symbols.

## How much work is left?

A **direct** result has a binding with the literal type `Name.Statement`. **Local** requires a named part or a conjunction in one project. **Split** needs parts from multiple projects. These labels describe the wrapper text. They count differently from MIT’s classification of named parts, because a wrapper may expose both a full statement and separate parts.

The 28 direct and 4 local routes fit one project each. For the 9 split routes we checked that the public definition files were byte-identical across the relevant projects. Shared source alone cannot make conflicting imports compatible. The generated Lean examples keep missing parts as explicit hypotheses.

All 56 wrappers are linked to upstream checks. The atlas has run **zero** downstream Lean builds. Two proof exports were parsed locally. A parsed export supports dependency tracing. Independent verification of the intended mathematical interpretation needs a separate argument.

## Which contribution pays off?

For a task q and statement s use `V(s,q) = supported units / requested units`. Choose units before comparing rows. For exact formal reuse count compiled consumers. For graph analysis count parsed exports. For blinded name recovery count unique correct matches among direct equalities. A dash means the benchmark has no such example. The **extra** column counts keys absent from the pinned reading index. See [methods](methods.md) for the sampling limits.

For review work, score a project-qualified symbol by the number of distinct statements whose wrappers mention it. The [review queue](../evidence/review_queue.tsv) ranks all 376 symbols. 54 occur in at least two statements and three occur in three. This counts potential readers of an annotation. It does not establish that any theorem logically needs that symbol. See the [three worked examples](review.md).

| Statement | Route | Bindings | Parsed / exports | Unique / tested | Extra |
|---|---|---:|---:|---:|---:|
| [AbcInequalityFields](#abcinequalityfields) | direct | 1 | 0/1 | 7/7 | 0 |
| [AbcInequalityRationals](#abcinequalityrationals) | direct | 1 | 1/1 | 4/4 | 0 |
| [AbcInequalityRelative](#abcinequalityrelative) | split | 2 | 0/2 | 11/11 | 11 |
| [ArtinHolomorphy](#artinholomorphy) | direct | 1 | 0/1 | — | 0 |
| [BogomolovMiyaokaYau](#bogomolovmiyaokayau) | direct | 1 | 0/1 | — | 0 |
| [BombieriLangConjecture](#bombierilangconjecture) | split | 2 | 0/2 | 20/20 | 0 |
| [BombieriLangHeights](#bombierilangheights) | split | 3 | 0/3 | 33/33 | 0 |
| [BombieriLangHypersurface](#bombierilanghypersurface) | direct | 1 | 0/1 | 8/12 | 0 |
| [ClassGroupsAndFields](#classgroupsandfields) | direct | 1 | 0/1 | 17/18 | 0 |
| [DedekindConjecture](#dedekindconjecture) | local | 2 | 0/2 | — | 0 |
| [EffectiveFaltings](#effectivefaltings) | direct | 1 | 0/1 | — | 0 |
| [EffectiveFaltingsCosets](#effectivefaltingscosets) | direct | 3 | 0/1 | 31/32 | 16 |
| [EffectiveMordell](#effectivemordell) | direct | 2 | 0/1 | — | 0 |
| [EffectiveMordellSharp](#effectivemordellsharp) | split | 2 | 0/2 | 15/15 | 15 |
| [EffectiveRidout](#effectiveridout) | direct | 1 | 0/1 | 4/5 | 0 |
| [EffectiveRoth](#effectiveroth) | direct | 1 | 0/1 | 1/1 | 0 |
| [EffectiveShafarevich](#effectiveshafarevich) | direct | 1 | 0/1 | — | 0 |
| [EffectiveSubspace](#effectivesubspace) | direct | 1 | 0/1 | 9/9 | 0 |
| [ErdosSzemeredi](#erdosszemeredi) | direct | 1 | 0/1 | 6/7 | 0 |
| [ExtendedRiemannHypothesis](#extendedriemannhypothesis) | direct | 1 | 1/1 | — | 0 |
| [FourTermEquation](#fourtermequation) | local | 1 | 0/1 | 3/3 | 3 |
| [FueterPolyaConjecture](#fueterpolyaconjecture) | split | 2 | 0/2 | 64/64 | 56 |
| [FueterPolyaExplicit](#fueterpolyaexplicit) | direct | 1 | 0/1 | 1/1 | 0 |
| [HeightConjecture](#heightconjecture) | direct | 1 | 0/1 | — | 0 |
| [LangSilvermanConjecture](#langsilvermanconjecture) | direct | 1 | 0/1 | 13/13 | 0 |
| [MordellPlaneCurves](#mordellplanecurves) | direct | 1 | 0/1 | 5/5 | 0 |
| [PolynomialValues](#polynomialvalues) | local | 2 | 0/2 | 7/7 | 7 |
| [SerreUniformityQuestion](#serreuniformityquestion) | split | 4 | 0/4 | 8/8 | 3 |
| [ShafarevichVarieties](#shafarevichvarieties) | local | 2 | 0/2 | 21/21 | 0 |
| [SharpMordellConjecture](#sharpmordellconjecture) | direct | 1 | 0/1 | — | 0 |
| [SkolemPositivity](#skolempositivity) | direct | 1 | 0/1 | 33/34 | 0 |
| [SkolemProblem](#skolemproblem) | direct | 1 | 0/1 | 20/21 | 0 |
| [SzpiroConjecture](#szpiroconjecture) | split | 2 | 0/2 | 21/26 | 10 |
| [SzpiroConjectureSharp](#szpiroconjecturesharp) | split | 2 | 0/2 | 30/32 | 16 |
| [TorsionConjecture](#torsionconjecture) | direct | 1 | 0/1 | 3/6 | 0 |
| [UniformBombieriLang](#uniformbombierilang) | direct | 1 | 0/1 | 11/11 | 0 |
| [UniformMordellCount](#uniformmordellcount) | direct | 1 | 0/1 | 1/1 | 1 |
| [UniformMordellCountSharp](#uniformmordellcountsharp) | split | 2 | 0/2 | 10/10 | 0 |
| [VojtaConjecture](#vojtaconjecture) | direct | 1 | 0/1 | — | 0 |
| [ZilberPinkConjecture](#zilberpinkconjecture) | direct | 1 | 0/1 | — | 0 |
| [ZilberPinkHeights](#zilberpinkheights) | direct | 1 | 0/1 | — | 0 |

## AbcInequalityFields

**Review question**  Which of the three inequalities can keep the degree fixed, and where does the field discriminant enter the bound?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-13 | [`w490576.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityFieldsProved.lean#L24) · `AbcInequalityFields.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityFields.lean#L82) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-13/index.html#AbcInequalityFieldsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-13/AbcInequalityFields.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-13/AbcInequalityFieldsProved.solution.ndjson.zst) |

Inspect [`absoluteLogHeight`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityFields.lean#L17) and [its equality to `w351061.ht`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityFieldsProved.lean#L9) in project-13. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## AbcInequalityRationals

**Review question**  How do positivity, coprimality and the radical of abc give the usual formulation for arbitrary positive epsilon from the sequence 1/(n+1)?

[MIT implication to Formal Conjectures](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html) · abc + two variants

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-11 | [`w072955.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/AbcInequalityRationalsProved.lean#L16) · `AbcInequalityRationals.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/AbcInequalityRationals.lean#L46) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#AbcInequalityRationalsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-11/AbcInequalityRationals.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-11/AbcInequalityRationalsProved.solution.ndjson.zst) |

Inspect [`tower`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/AbcInequalityRationals.lean#L28) and [its equality to `w351061.w719260`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/AbcInequalityRationalsProved.lean#L8) in project-11. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## AbcInequalityRelative

**Review question**  Which bound uses fixed degree, and what changes between the two explicit slopes in AllDegrees?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-02 | [`w079092.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/AbcInequalityRelativeProvedB.lean#L20) · `AbcInequalityRelative.AllDegrees` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/AbcInequalityRelative.lean#L67) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#AbcInequalityRelativeProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-02/AbcInequalityRelativeB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-02/AbcInequalityRelativeProvedB.solution.ndjson.zst) |
| project-13 | [`w001493.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityRelativeProvedA.lean#L17) · `AbcInequalityRelative.RelativeForm` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityRelative.lean#L67) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-13/index.html#AbcInequalityRelativeProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-13/AbcInequalityRelativeA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-13/AbcInequalityRelativeProvedA.solution.ndjson.zst) |

Inspect [`absoluteLogHeight`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityRelative.lean#L14) and [its equality to `w351061.ht`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityRelativeProvedA.lean#L10) in project-13. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## ArtinHolomorphy

**Review question**  Where is existence of Euler factors established, and where does the continuation work for every admissible choice?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-zeros | [`w897157`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ArtinHolomorphyProved.lean#L4) · `ArtinHolomorphy.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ArtinHolomorphy.lean#L57) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html#ArtinHolomorphyProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-zeros/ArtinHolomorphy.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-zeros/ArtinHolomorphyProved.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## BogomolovMiyaokaYau

**Review question**  Which of the seven conjuncts would a derivation of the surface inequality actually use, and what geometric inputs would it still need?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-02 | [`w954115.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/BogomolovMiyaokaYauProved.lean#L10) · `BogomolovMiyaokaYau.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/BogomolovMiyaokaYau.lean#L320) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#BogomolovMiyaokaYauProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-02/BogomolovMiyaokaYau.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-02/BogomolovMiyaokaYauProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

[Back to table](#which-contribution-pays-off)

## BombieriLangConjecture

**Review question**  What extra hyperbolicity assumptions enter when passing from the bound to the finiteness claims?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-01 | [`w692440.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/BombieriLangConjectureProvedB.lean#L45) · `BombieriLangConjecture.LangVojtaFiniteness` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/BombieriLangConjecture.lean#L223) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html#BombieriLangConjectureProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-01/BombieriLangConjectureB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-01/BombieriLangConjectureProvedB.solution.ndjson.zst) |
| project-05 | [`w453711.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangConjectureProvedA.lean#L50) · `BombieriLangConjecture.BombieriLangBound` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangConjecture.lean#L223) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#BombieriLangConjectureProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/BombieriLangConjectureA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/BombieriLangConjectureProvedA.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`Bounded`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangConjecture.lean#L13) and [its equality to `w439130.V.w618655.v992012`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangConjectureProvedA.lean#L7) in project-05. The internal name appears in wrappers for 3 statement(s) there.

[Interpretation to test for `w439130.V.w618655.w854558`](../annotations/algebraic.json)

[Interpretation to test for `w439130.V.w618655.v992012`](../annotations/bounded.json)

[Interpretation to test for `w439130.V.w618655.w536890`](../annotations/exceptional.json)

[Back to table](#which-contribution-pays-off)

## BombieriLangHeights

**Review question**  What are the input and output encodings of the algorithm, and how do they relate to the bounds from forms and equations?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-04 | [`w623813.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHeightsProvedA.lean#L105) · `BombieriLangHeights.FromEquations` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHeights.lean#L424) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-04/index.html#BombieriLangHeightsProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-04/BombieriLangHeightsA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-04/BombieriLangHeightsProvedA.solution.ndjson.zst) |
| project-05 | [`w193599.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangHeightsProvedC.lean#L34) · `BombieriLangHeights.WithForms` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangHeights.lean#L424) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#BombieriLangHeightsProvedC) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/BombieriLangHeightsC.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/BombieriLangHeightsProvedC.solution.ndjson.zst) |
| project-09 | [`w349047.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-09/src/Statements/BombieriLangHeightsProvedD.lean#L37) · `BombieriLangHeights.ExplicitlyComputed` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-09/src/Statements/BombieriLangHeights.lean#L424) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-09/index.html#BombieriLangHeightsProvedD) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-09/BombieriLangHeightsD.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-09/BombieriLangHeightsProvedD.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 2 of these exports. Both listed Lean kernel checks passed.

Inspect [`Bounded`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangHeights.lean#L13) and [its equality to `w439130.V.w618655.v992012`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/BombieriLangHeightsProvedC.lean#L7) in project-05. The internal name appears in wrappers for 3 statement(s) there.

[Interpretation to test for `w439130.V.w618655.w854558`](../annotations/algebraic.json)

[Interpretation to test for `w439130.V.w618655.v992012`](../annotations/bounded.json)

[Interpretation to test for `w439130.V.w618655.w536890`](../annotations/exceptional.json)

[Back to table](#which-contribution-pays-off)

## BombieriLangHypersurface

**Review question**  Which size parameters does SizedDataExist supply for the one-hypersurface bound?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-04 | [`w702949.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHypersurfaceProved.lean#L58) · `BombieriLangHypersurface.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHypersurface.lean#L190) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-04/index.html#BombieriLangHypersurfaceProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-04/BombieriLangHypersurface.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-04/BombieriLangHypersurfaceProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`Bounded`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHypersurface.lean#L13) and [its equality to `w439130.V.w618655.v992012`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/BombieriLangHypersurfaceProved.lean#L8) in project-04. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## ClassGroupsAndFields

**Review question**  Which parameters enter the fifth and sixth exponentials, and are their hypotheses the same?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-11 | [`w193900.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/ClassGroupsAndFieldsProved.lean#L32) · `ClassGroupsAndFields.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/ClassGroupsAndFields.lean#L137) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#ClassGroupsAndFieldsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-11/ClassGroupsAndFields.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-11/ClassGroupsAndFieldsProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`tower`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/ClassGroupsAndFields.lean#L14) and [its equality to `w351061.w719260`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/ClassGroupsAndFieldsProved.lean#L6) in project-11. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## DedekindConjecture

**Review question**  Compare the quotient and compositum identities. Where does the half-plane restriction end and the entire extension begin?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-zeros | [`w257247.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/DedekindConjectureProvedC.lean#L8) · `DedekindConjecture.Quotient` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/DedekindConjecture.lean#L22) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html#DedekindConjectureProvedC) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-zeros/DedekindConjectureC.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-zeros/DedekindConjectureProvedC.solution.ndjson.zst) |
| project-zeros | [`w638770.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/DedekindConjectureProvedE.lean#L87) · `DedekindConjecture.Compositum` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/DedekindConjecture.lean#L22) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html#DedekindConjectureProvedE) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-zeros/DedekindConjectureE.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-zeros/DedekindConjectureProvedE.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## EffectiveFaltings

**Review question**  Does existence of the bounding function give an evaluation procedure? Which chart data are supplied by AdditionLawsExist?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-02 | [`w490576.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/EffectiveFaltingsProved.lean#L26) · `EffectiveFaltings.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/EffectiveFaltings.lean#L119) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#EffectiveFaltingsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-02/EffectiveFaltings.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-02/EffectiveFaltingsProved.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## EffectiveFaltingsCosets

**Review question**  Does the cut-out weight control the same quantity as the Ackermann bound? Identify each input and output.

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-05 | [`w601852.w314313`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L208) · `EffectiveFaltingsCosets.AckermannBounds` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosets.lean#L428) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#EffectiveFaltingsCosetsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/EffectiveFaltingsCosets.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/EffectiveFaltingsCosetsProved.solution.ndjson.zst) |
| project-05 | [`w601852.w754360`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L211) · `EffectiveFaltingsCosets.CutOutInWeight` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosets.lean#L428) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#EffectiveFaltingsCosetsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/EffectiveFaltingsCosets.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/EffectiveFaltingsCosetsProved.solution.ndjson.zst) |
| project-05 | [`w601852.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L214) · `EffectiveFaltingsCosets.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosets.lean#L428) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#EffectiveFaltingsCosetsProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/EffectiveFaltingsCosets.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/EffectiveFaltingsCosetsProved.solution.ndjson.zst) |

Inspect [`Bounded`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosets.lean#L67) and [its equality to `w439130.V.w618655.v992012`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/EffectiveFaltingsCosetsProved.lean#L19) in project-05. The internal name appears in wrappers for 3 statement(s) there.

[Interpretation to test for `w439130.V.w618655.w854558`](../annotations/algebraic.json)

[Interpretation to test for `w439130.V.w618655.v992012`](../annotations/bounded.json)

[Interpretation to test for `w439130.V.w618655.w536890`](../annotations/exceptional.json)

[Back to table](#which-contribution-pays-off)

## EffectiveMordell

**Review question**  How does the plane genus criterion discharge the hypothesis in JointStatement?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w739354.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellProved.lean#L20) · `EffectiveMordell.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordell.lean#L106) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#EffectiveMordellProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/EffectiveMordell.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/EffectiveMordellProved.solution.ndjson.zst) |
| project-03 | [`w739354.row`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellProved.lean#L23) · `EffectiveMordell.JointStatement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordell.lean#L106) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#EffectiveMordellProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/EffectiveMordell.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/EffectiveMordellProved.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## EffectiveMordellSharp

**Review question**  Separate the smooth plane and superelliptic cases from the number-field Mordell and Siegel conclusions. Which ones require integrality?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w281325.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellSharpProvedA.lean#L20) · `EffectiveMordellSharp.Special` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellSharp.lean#L121) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#EffectiveMordellSharpProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/EffectiveMordellSharpA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/EffectiveMordellSharpProvedA.solution.ndjson.zst) |
| project-06 | [`w638209.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/EffectiveMordellSharpProvedB.lean#L21) · `EffectiveMordellSharp.AllDegrees` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/EffectiveMordellSharp.lean#L121) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#EffectiveMordellSharpProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-06/EffectiveMordellSharpB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-06/EffectiveMordellSharpProvedB.solution.ndjson.zst) |

Inspect [`absoluteLogHeight`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellSharp.lean#L14) and [its equality to `w351061.ht`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveMordellSharpProvedA.lean#L10) in project-03. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## EffectiveRidout

**Review question**  Where does the chosen finite set of primes enter the local product and the explicit threshold?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w893560.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveRidoutProved.lean#L16) · `EffectiveRidout.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveRidout.lean#L50) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#EffectiveRidoutProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/EffectiveRidout.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/EffectiveRidoutProved.solution.ndjson.zst) |

Inspect [`coefficientNorm`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveRidout.lean#L16) and [its equality to `w439130.v447140.v804937`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/EffectiveRidoutProved.lean#L5) in project-03. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## EffectiveRoth

**Review question**  For a given integer polynomial and n, how large must the denominator be before the strict approximation bound applies?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-11 | [`w310549.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveRothProved.lean#L12) · `EffectiveRoth.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveRoth.lean#L24) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#EffectiveRothProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-11/EffectiveRoth.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-11/EffectiveRothProved.solution.ndjson.zst) |

Inspect [`rothExplicitThreshold`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveRoth.lean#L12) and [its equality to `w403962.w926509.w943374`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveRothProved.lean#L5) in project-11. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## EffectiveShafarevich

**Review question**  What data witness good reduction outside the chosen set, and what size of model follows?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-02 | [`w729630.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/EffectiveShafarevichProved.lean#L4) · `EffectiveShafarevich.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/EffectiveShafarevich.lean#L99) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#EffectiveShafarevichProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-02/EffectiveShafarevich.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-02/EffectiveShafarevichProved.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## EffectiveSubspace

**Review question**  How would one pass from a bounded nonzero normal for each point to a single finite list of hyperplanes?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-11 | [`w546447.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveSubspaceProved.lean#L20) · `EffectiveSubspace.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveSubspace.lean#L72) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#EffectiveSubspaceProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-11/EffectiveSubspace.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-11/EffectiveSubspaceProved.solution.ndjson.zst) |

Inspect [`infiniteNorm`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveSubspace.lean#L20) and [its equality to `w439130.v447140.v804606.w467041`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/EffectiveSubspaceProved.lean#L5) in project-11. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## ErdosSzemeredi

**Review question**  What must be specialized in ThreeSets to recover a one-set sum-product bound, and how does ManyTerms change the constant?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w574923.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/ErdosSzemerediProved.lean#L20) · `ErdosSzemeredi.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/ErdosSzemeredi.lean#L60) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#ErdosSzemerediProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/ErdosSzemeredi.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/ErdosSzemerediProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`tower`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/ErdosSzemeredi.lean#L29) and [its equality to `w351061.w719260`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/ErdosSzemerediProved.lean#L8) in project-03. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## ExtendedRiemannHypothesis

**Review question**  How does the entire regularization treat the pole at 1? What is needed to extend the bridge beyond fields in Type?

[MIT implication to Formal Conjectures](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html) · ERH for K : Type

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-zeros | [`w493061.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ExtendedRiemannHypothesisProvedB.lean#L10) · `ExtendedRiemannHypothesis.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ExtendedRiemannHypothesis.lean#L8) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html#ExtendedRiemannHypothesisProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-zeros/ExtendedRiemannHypothesisB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-zeros/ExtendedRiemannHypothesisProvedB.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## FourTermEquation

**Review question**  Why are N = 8 and pairwise cancellation excluded, and which configurations does the height bound still cover?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-12 | [`w532850.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-12/src/Statements/FourTermEquationProvedA.lean#L16) · `FourTermEquation.Bound` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-12/src/Statements/FourTermEquation.lean#L34) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-12/index.html#FourTermEquationProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-12/FourTermEquationA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-12/FourTermEquationProvedA.solution.ndjson.zst) |

Inspect [`count`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-12/src/Statements/FourTermEquation.lean#L14) and [its equality to `w439130.w559789.Field.v655071`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-12/src/Statements/FourTermEquationProvedA.lean#L10) in project-12. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## FueterPolyaConjecture

**Review question**  Which claim concerns integer pairing, which rules out rational pairing, and which yields only rational injectivity?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-05 | [`w484705.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjectureProvedB.lean#L198) · `FueterPolyaConjecture.RationalCase` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjecture.lean#L279) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#FueterPolyaConjectureProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/FueterPolyaConjectureB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/FueterPolyaConjectureProvedB.solution.ndjson.zst) |
| project-07 | [`w966573.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/FueterPolyaConjectureProvedA.lean#L19) · `FueterPolyaConjecture.IntegerStatement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/FueterPolyaConjecture.lean#L279) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-07/index.html#FueterPolyaConjectureProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-07/FueterPolyaConjectureA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-07/FueterPolyaConjectureProvedA.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`constantSizeC`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjecture.lean#L48) and [its equality to `w439130.w949381.w468242`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/FueterPolyaConjectureProvedB.lean#L9) in project-05. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## FueterPolyaExplicit

**Review question**  Verify the domain and parity of the exponent and the six iterations starting at 421. Does the conclusion require surjectivity?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w223513.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/FueterPolyaExplicitProved.lean#L11) · `FueterPolyaExplicit.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/FueterPolyaExplicit.lean#L16) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#FueterPolyaExplicitProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/FueterPolyaExplicit.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/FueterPolyaExplicitProved.solution.ndjson.zst) |

Inspect [`InjectiveFrom`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/FueterPolyaExplicit.lean#L11) and [its equality to `w439130.v648205.w308999.w920831`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/FueterPolyaExplicitProved.lean#L5) in project-03. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## HeightConjecture

**Review question**  Where are stability of degree and sharpness of slope used in the semiabelian and dual height bounds?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w390513.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/HeightConjectureProved.lean#L5) · `HeightConjecture.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/HeightConjecture.lean#L303) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#HeightConjectureProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/HeightConjecture.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/HeightConjectureProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

[Back to table](#which-contribution-pays-off)

## LangSilvermanConjecture

**Review question**  Which conclusions need generation in addition to linear independence, and where does the regulator occur?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-01 | [`w189314.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/LangSilvermanConjectureProved.lean#L136) · `LangSilvermanConjecture.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/LangSilvermanConjecture.lean#L375) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html#LangSilvermanConjectureProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-01/LangSilvermanConjecture.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-01/LangSilvermanConjectureProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`placeOrder`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/LangSilvermanConjecture.lean#L39) and [its equality to `w439130.w611278.w316878`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/LangSilvermanConjectureProved.lean#L10) in project-01. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## MordellPlaneCurves

**Review question**  What normalization converts the maximum of two affine heights into a bound for a chosen curve model?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-11 | [`w363960.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/MordellPlaneCurvesProved.lean#L16) · `MordellPlaneCurves.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/MordellPlaneCurves.lean#L67) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#MordellPlaneCurvesProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-11/MordellPlaneCurves.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-11/MordellPlaneCurvesProved.solution.ndjson.zst) |

Inspect [`absoluteLogHeight`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/MordellPlaneCurves.lean#L18) and [its equality to `w351061.ht`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/Statements/MordellPlaneCurvesProved.lean#L5) in project-11. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## PolynomialValues

**Review question**  Which assumptions force degree two for a sector, and which lead only to FewValues?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-07 | [`w364194.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValuesProvedA.lean#L17) · `PolynomialValues.FewValues` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValues.lean#L53) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-07/index.html#PolynomialValuesProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-07/PolynomialValuesA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-07/PolynomialValuesProvedA.solution.ndjson.zst) |
| project-07 | [`w338165.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValuesProvedB.lean#L16) · `PolynomialValues.Sectors` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValues.lean#L53) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-07/index.html#PolynomialValuesProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-07/PolynomialValuesB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-07/PolynomialValuesProvedB.solution.ndjson.zst) |

Inspect [`evaluation`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValues.lean#L15) and [its equality to `w439130.v648205.w626428.ev`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/PolynomialValuesProvedA.lean#L10) in project-07. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## SerreUniformityQuestion

**Review question**  For each of the four targets, record the prime cutoff, the determinant condition and when full image follows from containment of SL.

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-04 | [`w764040.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/SerreUniformityQuestionProvedWB.lean#L13) · `SerreUniformityQuestion.StrongUniformity` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/SerreUniformityQuestion.lean#L105) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-04/index.html#SerreUniformityQuestionProvedWB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-04/SerreUniformityQuestionWB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-04/SerreUniformityQuestionProvedWB.solution.ndjson.zst) |
| project-06 | [`w081103.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/SerreUniformityQuestionProvedWA.lean#L22) · `SerreUniformityQuestion.LargeImageAbove (2 ^ 2 ^ 2 ^ 20)` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/SerreUniformityQuestion.lean#L105) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#SerreUniformityQuestionProvedWA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-06/SerreUniformityQuestionWA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-06/SerreUniformityQuestionProvedWA.solution.ndjson.zst) |
| project-07 | [`w041520.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/SerreUniformityQuestionProvedWD.lean#L13) · `SerreUniformityQuestion.SerreUniformityRatAbove (2 ^ 2 ^ 161)` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-07/src/Statements/SerreUniformityQuestion.lean#L105) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-07/index.html#SerreUniformityQuestionProvedWD) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-07/SerreUniformityQuestionWD.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-07/SerreUniformityQuestionProvedWD.solution.ndjson.zst) |
| project-08 | [`w245239.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/SerreUniformityQuestionProvedWC.lean#L13) · `SerreUniformityQuestion.SerreUniformity` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/SerreUniformityQuestion.lean#L105) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-08/index.html#SerreUniformityQuestionProvedWC) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-08/SerreUniformityQuestionWC.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-08/SerreUniformityQuestionProvedWC.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 2 of these exports. Both listed Lean kernel checks passed.

Inspect [`StrongUniformity`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/SerreUniformityQuestion.lean#L47) and [its equality to `w882379`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/SerreUniformityQuestionProvedWB.lean#L8) in project-04. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## ShafarevichVarieties

**Review question**  Which rigidity and reduction hypotheses distinguish the general claim from the count for smooth hypersurfaces?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-01 | [`w190838.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarietiesProvedA.lean#L16) · `ShafarevichVarieties.Hypersurfaces` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarieties.lean#L240) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html#ShafarevichVarietiesProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-01/ShafarevichVarietiesA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-01/ShafarevichVarietiesProvedA.solution.ndjson.zst) |
| project-01 | [`w836680.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarietiesProvedB.lean#L60) · `ShafarevichVarieties.Varieties` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarieties.lean#L240) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html#ShafarevichVarietiesProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-01/ShafarevichVarietiesB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-01/ShafarevichVarietiesProvedB.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 2 of these exports. Both listed Lean kernel checks passed.

Inspect [`IsSmoothForm`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarieties.lean#L15) and [its equality to `w341306.w209013`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/ShafarevichVarietiesProvedA.lean#L5) in project-01. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## SharpMordellConjecture

**Review question**  Which base rings occur in Rings, and how do those hypotheses affect use of the sharp inequality?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-02 | [`w256726.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/SharpMordellConjectureProved.lean#L49) · `SharpMordellConjecture.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/SharpMordellConjecture.lean#L782) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#SharpMordellConjectureProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-02/SharpMordellConjecture.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-02/SharpMordellConjectureProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

[Back to table](#which-contribution-pays-off)

## SkolemPositivity

**Review question**  For a simple recurrence, which conclusions decide positivity at every index and which allow a finite exceptional prefix?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w888854.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemPositivityProved.lean#L55) · `SkolemPositivity.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemPositivity.lean#L201) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#SkolemPositivityProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/SkolemPositivity.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/SkolemPositivityProved.solution.ndjson.zst) |

Inspect [`IsLinearRecurrence`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemPositivity.lean#L16) and [its equality to `w439130.v447140.v804606.w806292`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemPositivityProved.lean#L6) in project-03. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## SkolemProblem

**Review question**  How do the two integer lists encode a recurrence? Distinguish deciding existence of a zero from computing an explicit periodic description.

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w106464.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemProblemProved.lean#L43) · `SkolemProblem.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemProblem.lean#L172) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#SkolemProblemProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/SkolemProblem.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/SkolemProblemProved.solution.ndjson.zst) |

Inspect [`tower`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemProblem.lean#L12) and [its equality to `w351061.w719260`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/SkolemProblemProved.lean#L10) in project-03. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## SzpiroConjecture

**Review question**  What computability assertion accompanies OverField, and what minimality hypothesis enters OverRationals?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-05 | [`w307933.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/SzpiroConjectureProvedA.lean#L40) · `SzpiroConjecture.OverField ∧ SzpiroConjecture.ConstantComputable` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-05/src/Statements/SzpiroConjecture.lean#L188) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html#SzpiroConjectureProvedA) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-05/SzpiroConjectureA.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-05/SzpiroConjectureProvedA.solution.ndjson.zst) |
| project-10 | [`w266767.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjectureProvedB.lean#L77) · `SzpiroConjecture.OverRationals` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjecture.lean#L188) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-10/index.html#SzpiroConjectureProvedB) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-10/SzpiroConjectureB.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-10/SzpiroConjectureProvedB.solution.ndjson.zst) |

Inspect [`tower`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjecture.lean#L11) and [its equality to `w351061.w719260`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjectureProvedB.lean#L9) in project-10. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## SzpiroConjectureSharp

**Review question**  How does the choice of k trade off the prefactor against the exponent in the Tamagawa-product bound?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-01 | [`w791800.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/SzpiroConjectureSharpProvedF.lean#L33) · `SzpiroConjectureSharp.OverField` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/SzpiroConjectureSharp.lean#L249) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html#SzpiroConjectureSharpProvedF) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-01/SzpiroConjectureSharpF.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-01/SzpiroConjectureSharpProvedF.solution.ndjson.zst) |
| project-10 | [`w345333.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjectureSharpProvedQ.lean#L91) · `SzpiroConjectureSharp.OverRationals` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjectureSharp.lean#L249) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-10/index.html#SzpiroConjectureSharpProvedQ) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-10/SzpiroConjectureSharpQ.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-10/SzpiroConjectureSharpProvedQ.solution.ndjson.zst) |

Inspect [`tower`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjectureSharp.lean#L11) and [its equality to `w351061.w719260`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-10/src/Statements/SzpiroConjectureSharpProvedQ.lean#L9) in project-10. The internal name appears in wrappers for 2 statement(s) there.

[Back to table](#which-contribution-pays-off)

## TorsionConjecture

**Review question**  Which cardinality bound applies to rational torsion and which uses fixed geometric points? What role does the CM condition play?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-01 | [`w200431.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/TorsionConjectureProved.lean#L44) · `TorsionConjecture.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/TorsionConjecture.lean#L85) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html#TorsionConjectureProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-01/TorsionConjecture.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-01/TorsionConjectureProved.solution.ndjson.zst) |

Inspect [`Algebraic`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/TorsionConjecture.lean#L13) and [its equality to `w630365.v864631`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-01/src/Statements/TorsionConjectureProved.lean#L9) in project-01. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## UniformBombieriLang

**Review question**  Which hypotheses give a cardinality bound on the whole set of rational points, and when is only an exceptional set controlled?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-04 | [`w823025.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/UniformBombieriLangProved.lean#L21) · `UniformBombieriLang.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/UniformBombieriLang.lean#L99) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-04/index.html#UniformBombieriLangProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-04/UniformBombieriLang.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-04/UniformBombieriLangProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`Closed`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/UniformBombieriLang.lean#L19) and [its equality to `w848704.v556251`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-04/src/Statements/UniformBombieriLangProved.lean#L5) in project-04. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## UniformMordellCount

**Review question**  Which curve and field parameters enter degreeBound, and how are rational points represented?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-08 | [`w958279.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/UniformMordellCountProved.lean#L19) · `UniformMordellCount.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/UniformMordellCount.lean#L70) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-08/index.html#UniformMordellCountProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-08/UniformMordellCount.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-08/UniformMordellCountProved.solution.ndjson.zst) |

Inspect [`degreeBound`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/UniformMordellCount.lean#L19) and [its equality to `w439130.w839823.w565234`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/UniformMordellCountProved.lean#L12) in project-08. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## UniformMordellCountSharp

**Review question**  What does the Count conclusion give without Model, and which parameters are needed for the stronger model bound?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-03 | [`w767795.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/UniformMordellCountSharpProvedC.lean#L36) · `UniformMordellCountSharp.Count` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/UniformMordellCountSharp.lean#L113) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#UniformMordellCountSharpProvedC) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-03/UniformMordellCountSharpC.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-03/UniformMordellCountSharpProvedC.solution.ndjson.zst) |
| project-08 | [`w138221.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/UniformMordellCountSharpProvedM.lean#L58) · `UniformMordellCountSharp.Model` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-08/src/Statements/UniformMordellCountSharp.lean#L113) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-08/index.html#UniformMordellCountSharpProvedM) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-08/UniformMordellCountSharpM.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-08/UniformMordellCountSharpProvedM.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

Inspect [`formsOn`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/UniformMordellCountSharp.lean#L55) and [its equality to `w439130.w285463.w334086`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-03/src/Statements/UniformMordellCountSharpProvedC.lean#L13) in project-03. The internal name appears in wrappers for 1 statement(s) there.

[Back to table](#which-contribution-pays-off)

## VojtaConjecture

**Review question**  Compare the quantifier order in the two degree regimes. What can the exceptional locus and constants depend on?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-06 | [`w946862.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/VojtaConjectureProved.lean#L4) · `VojtaConjecture.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/VojtaConjecture.lean#L384) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#VojtaConjectureProved) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-06/VojtaConjecture.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-06/VojtaConjectureProved.solution.ndjson.zst) |

MIT reports a resource limit in an auxiliary check for 1 of these exports. Both listed Lean kernel checks passed.

[Back to table](#which-contribution-pays-off)

## ZilberPinkConjecture

**Review question**  Which data have to be supplied to the pure and mixed Shimura bounds, and what effectiveness is obtained in each case?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-zilber-pink | [`w078528.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkConjectureProvedC.lean#L5) · `ZilberPinkConjecture.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkConjecture.lean#L310) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zilber-pink/index.html#ZilberPinkConjectureProvedC) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-zilber-pink/ZilberPinkConjectureC.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-zilber-pink/ZilberPinkConjectureProvedC.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)

## ZilberPinkHeights

**Review question**  Compare existence of a model with bounds for arbitrary models. Which height estimate survives a change of presentation?

| Project | Binding and exact type | Evidence |
|---|---|---|
| project-zilber-pink | [`w225141.w765667`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkHeightsProvedC.lean#L4) · `ZilberPinkHeights.Statement` | [definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkHeights.lean#L392) · [checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zilber-pink/index.html#ZilberPinkHeightsProvedC) · [draft](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/blob/d157fb61c439e5f7b6d1d5a35ec68db50ee1f3a1/EntryPoints/project-zilber-pink/ZilberPinkHeightsC.lean) · [export](https://math.mit.edu/~drew/alpoge-anon-claude/exports/project-zilber-pink/ZilberPinkHeightsProvedC.solution.ndjson.zst) |

[Back to table](#which-contribution-pays-off)
