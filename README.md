# Math & Physics Papers

[中文导读](README.zh-CN.md) · [How to reproduce and cite a note](GUIDE.md)

JRMark-Lab publishes short, AI-assisted research notes in mathematics and physics. Each note contains a complete argument, the source used to typeset it, and a small independent check of selected steps. These are working papers without external peer review.

## The valence-bond twist

Four laboratories hold the legs of a spin ladder. On the last third of the ladder, the spins change their pairing. How much quantum communication would it take to reverse the change?

Start with **MPN-002** for the one-copy puzzle. **MPN-001** asks what happens when many copies are available but a few spins are missing.

| Note | Main observation | Read | Reproduce |
| --- | --- | --- | --- |
| [MPN-002 · Single-copy exchange](papers/2026/002-single-copy-twist/) | The two states agree on every cut spectrum. Exchanging the legs still costs an amount linear in the ladder length. | [PDF · 5 pages](papers/2026/002-single-copy-twist/paper.pdf) | [Proof source](papers/2026/002-single-copy-twist/paper.tex) · [Checks](papers/2026/002-single-copy-twist/checks/verify.py) |
| [MPN-001 · Location of erasures](papers/2026/001-erasure-location/) | Losing three spins on one rung costs more than losing them on three different rungs, even as the fraction lost tends to zero. | [PDF · 7 pages](papers/2026/001-erasure-location/paper.pdf) | [Proof source](papers/2026/001-erasure-location/paper.tex) · [Checks](papers/2026/001-erasure-location/checks/verify.py) |

The first result allows heralded success on one copy. The second requires an unconditional output with exponentially small infidelity, taking the copy limit before the length limit. Their numerical costs have different operational meanings.

## Archive

Each paper has a permanent number, a directory under `papers/<year>/`, and its own version tag. The note pages contain citation information, verification scope and revision history. To report a possible error, open an issue with the note number, version and equation or page.
