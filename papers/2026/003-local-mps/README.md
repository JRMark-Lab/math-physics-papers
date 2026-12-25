# One matrix product state for every short interval of a gapped chain

J. R. Ma · **MPN-003** · Quantum many-body physics · Version 1.2 · 25 December 2026 · Not peer reviewed · [doi:10.5281/zenodo.25639823](https://doi.org/10.5281/zenodo.25639823)

[Read the paper](paper.pdf) · [LaTeX](paper.tex) · [Finite checks](checks/verify.py) · [BibTeX](cite.bib) · [Collection](../../../README.md)

Take the unique ground state of a gapped nearest-neighbour Hamiltonian on an open chain. A single pure matrix product state reproduces its reduced state on every interval of at most $k$ sites within trace-norm error $\varepsilon$. The bond dimension can be chosen as $\exp\lbrace\tilde O([\log(k/\varepsilon)]^{3/4})\rbrace$, independent of the chain length. The $\tilde O$ hides powers of $\log\log(k/\varepsilon)$. The state is obtained by deleting bond labels from the exact canonical form.

For the alternating XX chain with couplings 2 and 1, the best worst-interval error at bond dimension $D$ is $\exp[-\Theta(\log^2 D)]$ as $D$ grows, for fixed $k\ge2$ and with the length taken to infinity first.

These are existence statements. The gapped-chain theorem uses two published lemmas of Dalzell and Brandão (arXiv 1903.10241, Lemmas 3 and 7) for the Schmidt tail and the decoupling of distant regions. The upper bound for the XX chain uses the second lemma. The remaining steps are proved in the paper.

Run `python -I -B checks/verify.py`. It checks

- the numerical constants of the criterion in rational arithmetic, and the block geometry for chains of up to 39 sites;
- the ordered projection identity, the block map identities and the relative operator bound on pseudo-random six-qubit states, in floating point;
- for the XX chain, the Fourier coefficients and the spectral bound for windows of up to seven cells, the Schmidt weights of the six-site ground state, the energy bound on sampled product states, and the configuration count.

It does not check the two cited lemmas, the general inequalities or the limits of large $N$ and $D$.

## Version history

- **1.2** · 25 December 2026 · Clarifications after an independent AI-assisted rederivation of all theorems. The case of one retained label is treated explicitly in the upper bound for the XX chain, and two phrases in the lower bound are made precise. The theorems are unchanged.
- **1.1** · 25 December 2026 · Author name added. The text and the theorems are unchanged.
- **1.0** · 25 December 2026 · Initial AI-assisted research note. Before release a separate AI-assisted review rederived the argument line by line. No human expert has reviewed it. [Build, citation and authorship details](../../../GUIDE.md).
