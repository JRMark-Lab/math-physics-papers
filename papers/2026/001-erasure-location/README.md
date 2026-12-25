# Three spin erasures and the cost of reversing a valence-bond twist

J. R. Ma · **MPN-001** · Quantum information · Version 1.3 · 25 December 2026 · Not peer reviewed · [doi:10.5281/zenodo.25639917](https://doi.org/10.5281/zenodo.25639917)

[Read the paper](paper.pdf) · [LaTeX](paper.tex) · [Finite checks](checks/verify.py) · [BibTeX](cite.bib) · [Collection](../../../README.md)

Three spins are erased in every copy of a four-party state. Erasing one spin on each of three rungs admits a cheaper reversal protocol than erasing all three on the same rung. The proof uses a coherent coupling of empirical label distributions for the upper bound and a projection on the erased system for the converse.

The output is unconditional. The allowed infidelity is $2^{-n/3}$. Costs are normalized by the number of copies and rungs, with the copy limit taken first.

| Quantity | Value |
| --- | ---: |
| Smaller binary-divergence root | 0.0547941854 |
| Upper bound for spread erasures | 0.0949063130 |
| Lower bound for clustered erasures | 0.1118724813 |

Run `python -I -B checks/verify.py` to verify the local singlet identities, the reduced cross terms, the three-vector frame, the cut prices and the constants. Integer arithmetic certifies the strict separation. The decimal numbers are approximations. The coupling and the asymptotic bounds are proved in the text.

## Version history

- **1.3** · 25 December 2026 · Clarifications after an independent AI-assisted rederivation. Spread erasures are stated to require $m\ge2$, inactive measurement slots are described more precisely, and the trivial projection is noted. The theorem and all constants are unchanged.
- **1.2** · 25 December 2026 · Author name added. The text and the theorem are unchanged.
- **1.1** · 25 December 2026 · Clarifications after a separate AI-assisted line-by-line check of the proof. The derivative used to order the two radii is written with its signed parameters, the measurement of unused pairs is specified, and several implicit conditions are stated. The theorem and all constants are unchanged.
- **1.0** · 25 December 2026 · Initial AI-assisted research note. [Build, citation and authorship details](../../../GUIDE.md).
