# Literature check and novelty boundary

**Check date:** 1 December 2026 (Asia/Singapore), corresponding to 30 November 2026 UTC during the research session.

This is a bounded literature search, not an assertion that every relevant paper has been found.

## Direct public open question

Anonymous, *Parity of affine Karpelevich containment on Markov rings*, Evidence Press, 3 November 2026, version 0.1.0-candidate.

- [Versioned manuscript snapshot](https://github.com/ipitchford/markov-ring-karpelevich-parity/blob/41525a2c9f6a17ebd8029424467e9c46fdf6693c/manuscript.md)
- [Archived version DOI](https://doi.org/10.5281/zenodo.23919139)
- [Author release page](https://evidencepress.org/releases/markov-ring-karpelevich-parity/)

Section 7.2, Proposition 7, gives a dimer lower bound and a winding-based upper bound for the odd-ring endpoint slope. It explicitly leaves the exact value open. Section 8.2 lists that quantity among the unresolved questions.

The source is an unrefereed AI-assisted research release. Its dimer construction is prior work. The present paper does not claim that construction, its parity counterexamples, or its lower bound as an original discovery.

The source repository's latest inspected main commit is 41525a2c9f6a17ebd8029424467e9c46fdf6693c. Its reported latest push was 3 November 2026. A focused check of the maintainer's recent public repository names/descriptions found no later matching endpoint-cone release.

## Inputs and nearest related work

| Source | What was inspected | Relation to this work |
|---|---|---|
| Ohga, Ito, Kolchinsky, PRL 131, 077101 (2023), [DOI](https://doi.org/10.1103/PhysRevLett.131.077101), arXiv:2303.13116v4 | Original PDF; equations (3), (6), and the observable formulation | Supplies the all-vector thermodynamic numerical-range sector |
| Meyer, SIAM Review 31, 240–272 (1989), [DOI](https://doi.org/10.1137/1031050) | Primary publisher record and abstract | Establishes classical stochastic-complement context; Schur elimination itself is not a novelty claim |
| Uhl–Seifert, J. Phys. A 52, 405002 (2019), [arXiv](https://arxiv.org/abs/1907.04260) | Primary abstract and bibliographic record | Background on affinity-dependent global spectral localization |
| Xu, Kolchinsky, Delvenne, Ito, PRL 135, 257102 (2025), [arXiv](https://arxiv.org/abs/2507.08938v2) | Primary abstract and bibliographic record | Geometric spectral constraints and the surrounding conjecture |
| Kolchinsky, Ohga, Ito, [arXiv:2605.15884v4](https://arxiv.org/abs/2605.15884v4), 26 November 2026 | Original HTML, main winding theorem and localization discussion | Gives global winding bounds; the present proof does not depend on its proof |
| Xu–Meng, [arXiv:2608.22934v2](https://arxiv.org/abs/2608.22934v2), 3 October 2026 | All six pages of the main PDF, including theorem, corollaries and discussion; separate supplementary material was not obtained | Uses geometric-mean kinetic caps and Floquet–Nevanlinna methods; its stated results do not give the present sharp endpoint constants |
| Baumann–Linnhoff-Popien, *Can One Hear the Size of a Clock?*, arXiv:2611.10252 | Main-paper review by a parallel research assistant | Mode-counting and drive bounds; no matching maximum-escape endpoint formula was found |

## Search scope

Searches combined terms such as Markov ring, endpoint, local slope, fixed affinity, Karpelevich, trace process, Schur complement, metastability, stationary numerical range, and the proposed formulas. The search included recent November 2026 results, rather than relying on the historical status of classical conjectures.

No matching all-parity, both-endpoint sharp formula was found in the inspected material. This is evidence supporting a novelty claim, not a guarantee of absolute priority.

## Claimed contributions

- A matching upper bound for the previously known odd-ring left-endpoint dimer lower bound, with no common-scale assumption.
- The exact even-ring left-endpoint formula.
- The exact right-endpoint formula under maximum-escape normalization.
- Attainability of every direction in the resulting closed tangent cones.
- The explicit trace-sector comparison estimate, stated with its assumptions and proof.
- A necessary maximal-closed-class condition for extremizing sequences.

## Not claimed as new or resolved

- The odd-ring dimer mechanism or its earlier counterexamples.
- The 2023 thermodynamic sector inequality.
- Perron–Doob transforms, Schur complements, or the general idea of metastable reduction.
- The full attainable spectral region, finite-distance boundary curvature, or a complete classification of every extremizer.
- External peer review, proof-assistant certification, or an academic-degree-level assessment.
