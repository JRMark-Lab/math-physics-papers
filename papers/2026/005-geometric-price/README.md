# A conditional Euclidean price for reversing a valence-bond twist

J. R. Ma · **MPN-005** · Quantum information · Version 1.2 · 25 December 2026 · Not peer reviewed · [doi:10.5281/zenodo.25639872](https://doi.org/10.5281/zenodo.25639872)

[Read the paper](paper.pdf) · [LaTeX](paper.tex) · [Finite checks](checks/verify.py) · [BibTeX](cite.bib) · [Collection](../../../README.md)

> **The main theorem is conditional.** It assumes results stated in two unrefereed OpenAI preprints, *Euclidean geometry in the asymptotic spectrum of tensors* (24 November 2026) and *Arithmetic tensor geometry* (December 2026). They appear in the paper as Hypotheses 2 and 3. The exact-conversion statement also uses Hypothesis 1. We compared the statements and normalizations with the originals. We have not verified their proofs.

Four laboratories convert $n$ copies of the twisted singlet ladder $\Omega_+$ into $n$ copies of $\Omega_-$. Any positive success probability is allowed, and the infidelity conditional on success is at most $2^{-\alpha n}$. Under the hypotheses the optimal cost per copy and rung is $\Delta_\alpha/6$, taking $n\to\infty$ before $L\to\infty$. Here $\Delta_\alpha=\max(0,3p_\alpha-2)$, and $p_\alpha$ is the largest $p\in[1/3,1]$ with $D(p\Vert 1/3)\le\alpha$. The best Euclidean placement of the four laboratories is a rectangle with sides 3 and 4 and diagonal 5. This rectangle, and the equality of all cut spectra, already appear in work of A. Houlberg (doi 10.5281/zenodo.25212836) on the same branch pattern with orthogonal labels. The paper describes the relation.

The companion note [MPN-004](../004-many-copy-price/) shows without these hypotheses that the cost is $\Delta_\alpha/3$ when $-\log_2P=o(nL)$. The factor of two saved here requires success probabilities exponentially small in $nL$. The upper bound rests on a duality theorem. It gives no explicit protocol and no control of the success probability.

| Part | Depends on |
| --- | --- |
| Geometric inequalities for the price table | proved in the text |
| Lower bound $\Delta_\alpha/6$ | Hypothesis 3 (correlation inequality) |
| Upper bound $\Delta_\alpha/6$ | Hypothesis 2 (curvature at every spectral point), Strassen duality, Ptolemy's inequality in CAT(0) spaces |
| Exact conversion, $L/6+O(1)$ per copy | Hypotheses 1 and 2, and the same duality and Ptolemy inputs |

Run `python -I -B checks/verify.py` to check the singlet identities, the price table of the rectangle, the 3:4:5 inequality on an integer grid, the entropy constants, the counting and rounding estimates, and the truncation error for up to four copies at $L=3$. The script does not test the hypotheses, the duality theorem or the limits.

## Version history

- **1.2** · 25 December 2026 · Clarifications after an independent AI-assisted rederivation that takes the hypotheses as given. The remark on general placements now includes the choice of words that it needs, and the assumption of finitely many rounds is stated with the task. The theorems are unchanged. The proofs in the two OpenAI preprints remain unverified by us.
- **1.1** · 25 December 2026 · Author name added. Two further December 2026 preprints on the spectrum of LOCC transformations are cited, and the author order of one reference is corrected. The theorems are unchanged.
- **1.0** · 25 December 2026 · Initial AI-assisted research note. Before release a separate AI-assisted review rederived the argument line by line. No human expert has reviewed it. [Build, citation and authorship details](../../../GUIDE.md).
