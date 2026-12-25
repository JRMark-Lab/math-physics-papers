# The many-copy price of exchanging two legs at a prescribed error exponent

J. R. Ma · **MPN-004** · Quantum information · Version 1.2 · 25 December 2026 · Not peer reviewed · [doi:10.5281/zenodo.25639870](https://doi.org/10.5281/zenodo.25639870)

[Read the paper](paper.pdf) · [LaTeX](paper.tex) · [Finite checks](checks/verify.py) · [BibTeX](cite.bib) · [Collection](../../../README.md)

Four laboratories convert $n$ copies of the twisted singlet ladder state $\Omega_+$ into $n$ copies of $\Omega_-$. The infidelity conditional on success must be at most $2^{-\alpha n}$. Let the required success probability $P_0$ satisfy $P_0\le2^{-8n}$ and $\log_2(1/P_0)=o(nL)$. Then the least cost per copy and rung is $\Delta_\alpha/3$, with $n\to\infty$ taken before $L\to\infty$. Here $\Delta_\alpha=\max(0,3p_\alpha-2)$, and $p_\alpha$ is the larger solution of $D(p\Vert1/3)=\alpha$ in bits, set to one for $\alpha\ge\log_23$.

The lower bound has the finite form $B+\frac32\log_2(1/P)\ge nm(3p-2)-6n-6$ with $L=3m$, for each fixed $p\in(2/3,1]$ with $D(p\Vert1/3)<\alpha$ once $L$ and then $n$ are large enough. It compares Schmidt ranks branch by branch. An explicit coherent protocol based on entanglement swapping matches the leading term.

For $\alpha\ge\log_23$ the price is $1/3$ of a pair per copy and rung. A single copy costs $2/3$ per rung ([MPN-002](../002-single-copy-twist/)). Many copies are cheaper because the source branches can be mixed so that the missing pairs are fewer and the surplus is spread over two matchings. The many-copy protocol succeeds with probability at least $2^{-8n}$. The same cost at constant success probability is not shown.

Run `python -I -B checks/verify.py` to check the rung identities, filter amplitudes, measurement slots, the cut inequality for all types with $n\le12$, the edge budget and routes for all types with up to 30 copies and $m\le10$, the counting bounds, Gram sums and success probabilities for three and six copies, and the constants. The script does not check the argument for general protocols, the coherence of the full protocol, or the limits. These are proved in the paper.

## Version history

- **1.2** · 25 December 2026 · Clarifications after an independent AI-assisted rederivation of all theorems. The assumption of finitely many rounds and outcomes is stated with the task, and the empty case of the corollary is noted. The theorems are unchanged.
- **1.1** · 25 December 2026 · Author name added, and the author order of one reference corrected. The theorems are unchanged.
- **1.0** · 25 December 2026 · Initial AI-assisted research note. Before release a separate AI-assisted review rederived the argument line by line. No human expert has reviewed it. [Build, citation and authorship details](../../../GUIDE.md).
