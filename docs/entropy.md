# A shared entropy estimate in rational abc and ERH

**Zator research note · 14 December 2026**

A graph decoder matched two differently named Lean theorems. They control the same cost of discretizing a Gaussian filtration. This note gives a shorter mathematical route to that bound. It sharpens the sufficient coefficient in one estimate from $(3+4\sqrt3)\pi\approx31.19037$ to $\pi/\sqrt3\approx1.81380$. The change is local. The full system still uses a common constant of 2,000 for a collection of estimates.

**Status.** The correspondence, paths and type fingerprints were computed from the published exports. The sharpening is a mathematical argument on paper. It has not been formalized or kernel-checked. No priority claim is made for the entropy inequalities.

## 1. What the decoder found

| Export | Module | Internal declaration | Body edges from root |
|---|---|---|---:|
| [Rational abc](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html) | P.M58553 | w403962.w233010.w619976.w702102 | 9 |
| [Extended Riemann hypothesis](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) | P.M93616 | w883580.v602443.w601343 | 6 |

These are value-reference paths in the exported terms. Neither path requires an import-only edge or an edge through a declaration’s type. Reachability by itself does not show logical necessity. The relevant paths are in [the path data](../evidence/different_names.json).

The first propagation pass matched the pair. The hidden-name comparison scored it as a disagreement. A second pass over the raw expressions, preserving referenced constants and universe data while discarding binder names, gave the same type digest on both sides. It was unique within each eligible candidate set.

    1ef81dc7bc31a4921a384b36e91b53336c721b56d16566440ffdc5a9377b348a

The rational abc proof bounds the integrand inline. ERH factors that step out into w883580.v602443.w257084. Both call w357961.w696420. Matching exact proof bodies would miss this correspondence. Type digests alone cannot tell us that two constants have the same implementation or that all referenced definitions agree across projects. The mathematical interpretation below also uses the source.

### Source map

| Module | Role in the estimate |
|---|---|
| P.M33392 | The step field of w357961.v622112 bounds negative degree by binary entropy on admissible steps. |
| P.M89238 and P.M35644 | w228818 gives a Gaussian tail. The relevant step’s dimension is this tail probability. |
| P.M59505 in project 11 | The discretization uses an upward ceiling. Outside the clipping interval the step becomes top or bottom. |
| P.M97536 and P.M44989 | Top and bottom have zero degree. |
| P.M36161 | The fourth Gaussian moment supplies an integrable majorant for the entropy. |
| P.M69642 and P.M45441 | D is the integral of negative degree, with integrability for the finite object. The target estimate is w461594. |
| P.M58553 in project 11 and P.M93616 in project zeros | Combine the step and integrability estimates to obtain the common bound. |

## 2. Change the variable being rounded

All logarithms are natural. Write $H(p)=-p\log p-(1-p)\log(1-p)$ with the continuous endpoint values. Fix any grid offset $\theta\in\mathbb R$ and spacing $\delta>0$. Let $X=\sigma Z$ with $Z$ standard normal and $\sigma\ge0$. Set

$$
g(t)=\theta+\delta\left\lceil\frac{t-\theta}{\delta}\right\rceil,\qquad
Y=\theta+\delta\left\lfloor\frac{X-\theta}{\delta}\right\rfloor.
$$

The two events $\{X\ge g(t)\}$ and $\{Y\ge t\}$ coincide, including grid boundaries. Both compare the same two integers. On the unclipped interval the step inequality gives $-\deg(\mathrm{step}(t))\le H(\Pr[X\ge g(t)])$. On the exterior the left side vanishes. Thus the published finiteness and integrability arguments reduce the estimate to

$$
D\le \mathcal E(Y),\qquad
\mathcal E(W)=\int_{\mathbb R} H(\Pr[W\ge t])\,dt.
$$

The remaining analysis works for arbitrary square-integrable $X$. A discrete law needs no smoothing.

## 3. A rank representation and the cost of the grid

Let $Q_W$ denote the generalized inverse CDF of $W$ and $\ell(u)=\log(u/(1-u))$. Then

$$
\mathcal E(W)=\int_0^1 Q_W(u)\ell(u)\,du.
$$

**Proof.** Passing to $H(F_W(t))$ changes the integrand at most on the countable set of atoms. Use $H(p)=\int_p^1\ell(u)\,du$. For each $t$, the set where $Q_W(u)>t$ is the upper interval starting at $F_W(t)$ up to endpoints. Subtract $\mathbf1_{0>t}$ inside the rank integral, which changes nothing because $\int_0^1\ell=0$. Now the absolute double integral is bounded by $\int_0^1 |Q_W(u)\ell(u)|\,du<\infty$ by Cauchy–Schwarz. Integrating the indicator difference in $t$ gives $Q_W(u)$. This proves the formula.

The log odds have squared norm $\pi^2/3$. Indeed $\int_0^1\log^2 u\,du=2$, and expanding $-\log(1-u)$ gives $\int_0^1\log u\log(1-u)\,du=\sum_{k\ge1}1/[k(k+1)^2]=2-\pi^2/6$. Centering the quantile therefore gives

$$
\mathcal E(X)\le\frac{\pi}{\sqrt3}\operatorname{sd}(X).
$$

For a nonconstant law equality holds precisely when the centered quantile is a positive multiple of the log odds, giving a logistic law. This is the established cumulative paired Shannon entropy extremum. See the [maximum entropy treatment, Appendix A.2](https://www.mdpi.com/1099-4300/22/1/91) and [cumulative paired entropy](https://www.mdpi.com/1099-4300/18/7/248).

The grid retains information about the sign of the displacement. Since $X-\delta\le Y\le X$, quantile monotonicity yields $-\delta\le Q_Y-Q_X\le0$. Only the lower half of the ranks can increase the integral. The integral of $-\ell$ on this half equals $\log 2$. Interchanging the sign gives the two-sided estimate

$$
|\mathcal E(Y)-\mathcal E(X)|\le\delta\log 2.
$$

This error coefficient is sharp across laws. Put equal mass at $-\epsilon$ and $\epsilon$, use a grid with offset zero and $0<\epsilon<\delta/2$. The two entropies are $2\epsilon\log 2$ and $\delta\log 2$. Let $\epsilon$ decrease to zero.

## 4. Substitute back into the two proofs

Here $\operatorname{sd}(X)=\sigma=\lVert x\rVert$, the scale identified with the source’s size term under the admissibility assumption. The established finiteness branch is unchanged. Therefore

$$
\boxed{D\le\frac{\pi}{\sqrt3}\sigma+\delta\log 2
       \le\frac{\pi}{\sqrt3}(\sigma+\delta).}
$$

For the Gaussian law specifically, define $C_G=\int_{\mathbb R}H(\Pr[Z\ge t])\,dt$. The same proof gives $D\le C_G\sigma+\delta\log2$. Quadrature gives $C_G\approx1.80639457113725$. This numerical value is illustrative. The rigorous coefficient above does not require quadrature. The published fourth-moment envelope integrates to $(3+4\sqrt3)\pi(\sigma+\delta)$ because $\mathbb E[Z^4]=3$. The ratio of sufficient coefficients is $12+3\sqrt3\approx17.196$. This ratio measures the analytic estimate only.

The original pointwise majorant can remain useful in other arguments. The replacement applies to this integrated conclusion. For a Lean implementation, retain each existing finiteness witness, replace the majorant-to-integral subproof by the quantile bound, then apply the same size identity. Check the stronger lemma in each environment before considering a shared implementation.

## 5. A reusable diagnostic

Let $W$ have positive standard deviation $s$ and standardized law $\widehat W$. Let $L$ be the centered variance-one logistic law. Expanding the squared difference of the two standardized quantiles gives the exact identity

$$
\mathcal E(W)=\frac{\pi s}{\sqrt3}
\left(1-\frac12 W_2^2(\widehat W,L)\right).
$$

Here $W_2$ denotes quadratic Wasserstein distance on the real line. This identifies the distributional slack left by the variance bound. The separate grid term measures loss from discretization. Both terms are observable without recovering any historical identifier.

## 6. Checks and scope

The numerical code in entropy.py tests 2,993 spacing and phase combinations, 8,979 clipped cases, and 2,000 finite laws, including ties and atoms. It also evaluates the Gaussian coefficient at two quadrature resolutions. The largest finite-law discrepancy between the quantile and direct formulas was below $7\times10^{-13}$. The derivation covers the $\sigma=0$ case directly since $X$ and $Y$ are then constant.

All paths and source references use the [MIT release](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html). This analysis makes no inference about the authors’ intentions. The original verification and the proposed sharpening have different evidence.
