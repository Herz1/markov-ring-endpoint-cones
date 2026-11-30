# Exact endpoint cones for Markov rings at fixed thermodynamic affinity

**Research preprint · v0.1.0 · 1 December 2026**

[Read the paper (PDF)](output/pdf/markov-ring-endpoint-cones.pdf) · [中文说明](README.zh-CN.md) · [Proof source](paper/main.tex) · [Reproduction guide](docs/reproduce.md) · [Novelty and provenance](docs/novelty.md)

This repository contains a complete written proof of sharp local spectral bounds for a positive bidirectional Markov ring with fixed cycle affinity. It resolves the exact odd-ring endpoint slope explicitly left open in [the 3 November 2026 public research manuscript, Section 7.2](https://github.com/ipitchford/markov-ring-karpelevich-parity/blob/41525a2c9f6a17ebd8029424467e9c46fdf6693c/manuscript.md), and extends the analysis to even rings and the other endpoint.

**Status:** AI-assisted research preprint. The arguments have undergone internal adversarial mathematical checks. External human peer review and proof-assistant formalization have not been obtained. The exact checks and numerical examples are supporting evidence, rather than a formal verification of the universal theorem.

## Main theorem

For a row generator on a ring, define

$$
r=\max_i(k_i^++k_i^-),\qquad
F=\left|\log\prod_i k_i^+/k_i^-\right|>0,\qquad
\nu=1+\lambda(Q)/r.
$$

**The normalization by the maximum escape rate is part of the theorem.** Equivalently, the stochastic matrix $P=I+Q/r$ has at least one zero diagonal entry.

Let $C_s(\Phi)=\tanh(\Phi/(2s))\cot(\pi/s)$. The exact maximal inward tangent slopes are:

| Endpoint | Dimensions with nonreal approaches | Sharp slope |
|---|---|---|
| $\nu\to-1$ | Odd $n\ge5$ | $C_{n-1}(2F)$ |
| $\nu\to-1$ | Even $n\ge6$ | $C_{n/2}(F)$ |
| $\nu\to+1$ | All $n\ge4$ | $C_{n-1}(F)$ |

For the left endpoint the ratio is $|\operatorname{Im}\nu|/(1+\operatorname{Re}\nu)$; for the right it is $|\operatorname{Im}\nu|/(1-\operatorname{Re}\nu)$.

Every intermediate direction is attainable at exactly the prescribed affinity. The full closed inward tangent cone is $\{x+iy:x\ge0,\ |y|\le cx\}$ with the corresponding constant $c$.

There are no nonreal approaches to the left endpoint for $n=3,4$, or to the right endpoint for $n=3$. Their full tangent cones are real rays. A limsup restricted to nonreal approaches is not silently assigned zero in these empty cases.

The affine normalization used in the public question divides imaginary parts by $\beta_n(F)=\tanh(F/(2n))$. Consequently,

$$
S_{2m+1}(F)=
\frac{\tanh(F/(2m))}{\tanh(F/(2(2m+1)))}
\cot\!\left(\frac{\pi}{2m}\right).
$$

## Why the proof needs more than first-order perturbation

Weak transition rates may vanish at several unrelated scales. The stationary distribution of a trace chain may also become arbitrarily unbalanced. The proof uses an explicit comparison error that does not contain the inverse of the smallest stationary probability.

For a block generator $R$ with eliminated block $Z$, write $N=(-Z)^{-1}$ and $A=W+UNV$. If the stationary numerical range of $A$ lies in a sector, a small eigenvalue $\lambda$ of $R$ lies within relative distance

$$
\eta=T\alpha+
\frac{|\lambda|T^2(b+\alpha)}{1-|\lambda|T},
\quad
T=\operatorname{tr}N,\quad
\alpha=\max_i(-A_{ii}),\quad
b=\max_i(UNV)_{ii},
$$

of that sector, provided $|\lambda|T<1$.

The thermodynamic numerical-range sector is a known result of [Ohga, Ito and Kolchinsky, PRL 131, 077101 (2023)](https://doi.org/10.1103/PhysRevLett.131.077101). Schur elimination and stochastic complementation are classical. The new claims are the sharp endpoint conclusions and the stated uniform comparison and its applications. The prior odd dimer lower construction is credited in the paper.

![Exact endpoint slopes](paper/figures/endpoint_slopes.png)

## Evidence and reproducibility

- Exact rational/symbolic audits: 56 left constructions, 48 right constructions, and 30 trace reductions.
- Identity controls detect an incorrect closing sign, a changed affinity, an omitted holding term, and a missing maximum-escape normalization.
- Numerical illustrations: 660 double-precision cases and 60 cases at 90 decimal-digit working precision.
- Multiscale stress tests: nine twelve-state examples with several separated time scales.
- In the most unbalanced example, the least trace stationary probability is about $3.33\times10^{-21}$ and the selected eigenvalue magnitude is about $1.98\times10^{-32}$. The explicit comparison bound is satisfied.

These are finite checks. The universal quantifiers are justified by the analytic proof in the manuscript.

~~~bash
python -m pip install -r requirements.txt
python src/check_exact.py
python -O src/check_exact.py
python src/run_numerics.py
python src/make_figures.py
~~~

The [reproduction guide](docs/reproduce.md) covers PDF building and the meaning of every output. The initial experiments were run on Windows with Python 3.10.7; the CI also exercises the mathematical checks on Linux.

## Repository map

| Path | Contents |
|---|---|
| [paper/main.tex](paper/main.tex) | Full theorem statements and proofs |
| [paper/references.bib](paper/references.bib) | Bibliographic sources |
| [src/endpoint_cones.py](src/endpoint_cones.py) | Exact-affinity constructions |
| [src/check_exact.py](src/check_exact.py) | Rational and symbolic audits |
| [src/run_numerics.py](src/run_numerics.py) | Endpoint convergence and multiscale checks |
| [src/make_figures.py](src/make_figures.py) | Publication figures and computed summary |
| [audit/exact_audit.json](audit/exact_audit.json) | Exact audit record |
| [audit/numerical_report.json](audit/numerical_report.json) | High-precision diagnostics |
| [data](data) | Reproducible numerical data |
| [docs/proof-map.md](docs/proof-map.md) | Dependencies and the main failure modes checked |

## Scope

The result is local at fixed finite $F>0$. It does not determine the full attainable spectral region or a global finite-distance cone. The affine formula has a one-sided limit as $F$ tends to zero; it is not evaluated at $F=0$.

The left endpoint corresponds to generator eigenvalues near $-2r$. Its tangent slope is not the usual oscillation-to-decay ratio of a slow stochastic clock.

## Citation and review

Use [CITATION.cff](CITATION.cff), and identify the work as a research preprint. Mathematical corrections and concrete counterexamples are welcome through repository issues; see [CONTRIBUTING.md](CONTRIBUTING.md).

Code: MIT. Manuscript and original figures: CC BY 4.0. Third-party source PDFs are not redistributed.
