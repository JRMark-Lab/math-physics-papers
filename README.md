# Math & Physics Papers

[Abstracts](https://jrmark-lab.github.io/math-physics-papers/) · [Informal overview](OVERVIEW.md) · [How to reproduce and cite a note](GUIDE.md)

This is a collection of short, AI-assisted research notes in mathematics and physics by J. R. Ma, maintained under the JRMark-Lab account. Each note contains a complete argument, the source used to typeset it, and a small independent check of selected steps. These are working papers without external peer review.

Questions and comments are welcome. Please [open an issue](https://github.com/JRMark-Lab/math-physics-papers/issues).

## What is here, and how far to trust it

- **Content.** One note on how well matrix product states describe gapped spin chains, and four on the communication cost of rearranging a four-party entangled state.
- **Use of AI.** OpenAI Codex and Anthropic Claude contributed to the development of the problems, proofs, texts and scripts. The author takes full responsibility for the contents.
- **Checking.** Separate AI-assisted reviews rederived the arguments before release. No human expert has reviewed them. The scripts test selected identities and constants. They do not prove the theorems.
- **Assumptions.** MPN-005 is conditional on two unrefereed preprints whose proofs we have not verified. MPN-003 uses two published lemmas of Dalzell and Brandão. The arguments in MPN-001, MPN-002 and MPN-004 are self-contained apart from standard facts.
- **Priority.** Each note describes the closest earlier work that a limited search found. If we missed or misdescribed a result, please open an issue and we will correct the note.

## Matrix product states for gapped chains

How large must the bond dimension be if one matrix product state is to be accurate on every short interval of an arbitrarily long chain?

| Note | Main result | Read | Reproduce |
| --- | --- | --- | --- |
| [MPN-003 · One state for every short interval](papers/2026/003-local-mps/) | For a unique gapped ground state on an open chain, bond dimension exp Õ(log<sup>3/4</sup>(k/ε)) suffices for all intervals of at most k sites, whatever the chain length. For an alternating XX chain the best error at bond dimension D is exp[−Θ(log²D)]. | [PDF](papers/2026/003-local-mps/paper.pdf) · [DOI](https://doi.org/10.5281/zenodo.25639823) | [Proof source](papers/2026/003-local-mps/paper.tex) · [Checks](papers/2026/003-local-mps/checks/verify.py) |

## The valence-bond twist

Four laboratories hold the legs of a spin ladder. On the last third of the ladder, the spins change their pairing. How much quantum communication would it take to reverse the change?

Start with **MPN-002** for the one-copy puzzle. **MPN-004** and **MPN-005** treat many copies, and **MPN-001** asks what happens when a few spins are missing.

| Note | Main result | Read | Reproduce |
| --- | --- | --- | --- |
| [MPN-002 · Single-copy exchange](papers/2026/002-single-copy-twist/) | The two states agree on every cut spectrum. Exchanging the legs still costs 2L/3 + O(1) for a ladder of length L. | [PDF](papers/2026/002-single-copy-twist/paper.pdf) · [DOI](https://doi.org/10.5281/zenodo.25639867) | [Proof source](papers/2026/002-single-copy-twist/paper.tex) · [Checks](papers/2026/002-single-copy-twist/checks/verify.py) |
| [MPN-004 · Many copies at a given error exponent](papers/2026/004-many-copy-price/) | The leading cost per copy and rung is Δ<sub>α</sub>/3 for success thresholds of at most 2<sup>−8n</sup> that are not exponentially small in nL. | [PDF](papers/2026/004-many-copy-price/paper.pdf) · [DOI](https://doi.org/10.5281/zenodo.25639870) | [Proof source](papers/2026/004-many-copy-price/paper.tex) · [Checks](papers/2026/004-many-copy-price/checks/verify.py) |
| [MPN-005 · Arbitrarily rare success](papers/2026/005-geometric-price/) | **Conditional on two unrefereed preprints whose proofs we have not verified.** The cost drops to Δ<sub>α</sub>/6. It is set by a 3:4:5 rectangle, which A. Houlberg found earlier for a labelled version of the problem. | [PDF](papers/2026/005-geometric-price/paper.pdf) · [DOI](https://doi.org/10.5281/zenodo.25639872) | [Proof source](papers/2026/005-geometric-price/paper.tex) · [Checks](papers/2026/005-geometric-price/checks/verify.py) |
| [MPN-001 · Location of erasures](papers/2026/001-erasure-location/) | Losing three spins on one rung costs more than losing them on three different rungs, even as the fraction lost tends to zero. | [PDF](papers/2026/001-erasure-location/paper.pdf) · [DOI](https://doi.org/10.5281/zenodo.25639917) | [Proof source](papers/2026/001-erasure-location/paper.tex) · [Checks](papers/2026/001-erasure-location/checks/verify.py) |

The numerical costs in these notes have different operational meanings. MPN-002 allows heralded success on one copy. MPN-004 and MPN-005 bound the infidelity conditional on success by 2<sup>−αn</sup> and differ in how rare success may be. MPN-001 requires an unconditional output with exponentially small infidelity. In all many-copy statements the copy limit is taken before the length limit.

## Licence

The texts, including PDFs and LaTeX sources, are available under [CC BY 4.0](LICENSE). The Python scripts are available under the [MIT licence](LICENSE-CODE). This applies to all released versions.

## Archive

Each paper has a permanent number, a directory under `papers/<year>/`, and its own version tag. The note pages contain citation information, verification scope and revision history. To report a possible error, open an issue with the note number, version and equation or page.
