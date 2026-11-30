# Proof dependencies and failure modes

## Dependency map

1. **Published input:** the arbitrary-observable thermodynamic asymmetry bound of Ohga–Ito–Kolchinsky (2023), equations (3) and (6), gives a stationary weighted numerical-range sector for every complex vector.
2. **Green kernel:** a principal-block inverse identity for a nonsingular M-matrix yields N^k <= (tr N)^(k-1) N entrywise.
3. **Weighted estimate:** stationarity bounds the off-diagonal trace matrix in its own weighted norm, uniformly even when the stationary measure degenerates.
4. **Quantitative comparison:** the exact Schur complement yields the explicit relative error eta in Proposition 3.3 of the manuscript (refer to the proposition title if numbering changes).
5. **Arbitrary-scale transfer:** retaining one representative per limiting closed class makes the eliminated Green kernel bounded and the trace exit scale tend to zero.
6. **Ring structure:** trace reduction onto at least three vertices preserves the oriented cycle affinity exactly.
7. **Left endpoint:** alternating signs, a double cover for odd n, and a Perron–Doob transform give a compact family of generators whose limiting closed classes each have at least two states.
8. **Right endpoint:** maximum-escape normalization prevents a limit of n absorbing states.
9. **Sharpness:** exact-affinity dimer families and a fast-state split-edge construction attain the upper constants.
10. **Full cones:** holding in one row of each dimer and a continuous row-slowdown path realize every intermediate direction.

## Specific objections checked

| Potential failure | Resolution |
|---|---|
| Only an eigenvalue sector is known | The PRL bound is for arbitrary observables, hence every complex vector |
| Perron vectors become singular | Doob exit rates are explicitly bounded; no positive lower bound on the Perron vector is assumed |
| Rates vanish at unrelated scales | The error is relative to the actual eigenvalue; a single common perturbation scale is not used |
| Stationary weights vanish | The estimate contains no inverse minimum stationary probability |
| Two-state traces merge parallel paths | A nonreal conjugate pair plus the stationary eigenvalue forces at least three limiting closed classes |
| A big-O remainder is divided by a smaller real part | First pass to normalized eigenvalue directions in a finite cone, then take slopes |
| Arbitrary holding invalidates the right constant | The domain explicitly requires maximum-escape normalization |
| A maximal slope is mistaken for the entire cone | Separate constructions realize all intermediate directions |
| An empty nonreal approach set is assigned slope zero | Small dimensions are stated separately; only their full real tangent cones use coefficient zero |
| Finite samples are presented as a proof | All universal arguments are analytic; computations are finite supporting checks |
| Prior constructions are claimed as new | The odd dimer mechanism and its prior lower bound are explicitly credited |

The internal audits were performed by AI assistants. They are not external human peer reviews.
