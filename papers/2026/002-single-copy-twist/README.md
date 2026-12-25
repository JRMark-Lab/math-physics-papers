# A linear price for exchanging two legs with identical cut spectra

J. R. Ma · **MPN-002** · Quantum information · Version 1.2 · 25 December 2026 · Not peer reviewed · [doi:10.5281/zenodo.25639867](https://doi.org/10.5281/zenodo.25639867)

[Read the paper](paper.pdf) · [LaTeX](paper.tex) · [Finite checks](checks/verify.py) · [BibTeX](cite.bib) · [Collection](../../../README.md)

All seven bipartitions have equal Schmidt spectra before and after the exchange. A fixed target branch nevertheless has a rank deficit relative to each source term on a suitable cut. The resulting lower bound matches the linear term of a coherent protocol.

For $L=3m$, the protocol spends at most $2m+12$ units and succeeds with probability $1/144$. At any fixed threshold in $(0,1/144]$, the optimal single-copy cost is $2m+O(1)$. The constant overhead need not be optimal.

Run `python -I -B checks/verify.py` to check the singlet symmetries, control filters, Bell measurement corrections, fixed-cut deficits and routing inventories for $1\le m\le 400$. The general proof and treatment of the measurement records are in the paper.

## Version history

- **1.2** · 25 December 2026 · Author name added. The description of Kempe's theorem now refers to isospectral marginal density matrices. The theorem is unchanged.
- **1.1** · 25 December 2026 · Adds the classical results of Bennett et al. and Kempe on states with equal reduced entropies or spectra, two recent unrefereed four-party examples with equal cut data, and the referee-assisted exchange setting. Corrects the first row of the inventory table in Section 3, which omitted two spare pairs. The theorem, its proof and the protocol cost are unchanged.
- **1.0** · 25 December 2026 · Initial AI-assisted research note. [Build, citation and authorship details](../../../GUIDE.md).
