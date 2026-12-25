# An informal overview

[Collection](README.md) · [Abstracts](https://jrmark-lab.github.io/math-physics-papers/) · [How to reproduce and cite a note](GUIDE.md)

This page introduces the five notes without proofs. The precise statements and assumptions are in the papers. None of the notes has been peer reviewed.

## Matrix product states for gapped chains

### MPN-003 · One state for every interval: how large must the bond dimension be?

In simulations of very long spin chains, the bond dimension is fixed while the length grows. The overlap with the true ground state then decays exponentially with the length, yet local expectation values stay accurate. This note asks how large the bond dimension must be for one pure matrix product state to reproduce the reduced state of every interval of at most $k$ sites within trace-norm error $\varepsilon$.

For the unique ground state of a gapped open chain, it is enough to delete some bond labels from the exact canonical form. The required bond dimension is $\exp\lbrace\tilde O([\log(k/\varepsilon)]^{3/4})\rbrace$. It grows more slowly than any power of $k/\varepsilon$ and does not depend on the length. The proof uses two lemmas of Dalzell and Brandão and assembles them differently, which removes the factor $k/\varepsilon$ from their bound.

The bond dimension cannot stay constant as the error decreases. For the XX chain with alternating couplings and fixed $k\ge2$, the best error at bond dimension $D$ is $\exp[-\Theta(\log^2D)]$. These are existence results. They give no algorithm for finding the state.

[Paper](papers/2026/003-local-mps/paper.pdf) · [Details and checks](papers/2026/003-local-mps/)

## A four-leg spin ladder

Four laboratories each hold one leg of a spin ladder. On every rung the four spins form two singlets, which can be done in three ways. On the last third of the ladder the pairing moves one step through the three options. The task is to reverse the direction of that step.

### MPN-002 · Every cut looks the same, so why does the exchange cost anything?

Four laboratories can be divided into two groups in seven ways. For each division the Schmidt spectrum is exactly the same before and after the exchange, so these spectra alone do not reveal how much quantum communication is needed.

The state is a superposition of three terms. Fixing one term of the target and choosing a suitable cut for each term of the input exposes a deficit. When success with at least a fixed probability is required, within the range stated in the paper, one copy of length $L$ costs $2L/3+O(1)$. The note gives an explicit protocol with success probability $1/144$.

[Paper](papers/2026/002-single-copy-twist/paper.pdf) · [Details and checks](papers/2026/002-single-copy-twist/)

### MPN-004 · How much cheaper are many copies?

When $n$ ladders are processed together, a deficit in one copy can be covered by a surplus in another. Suppose the infidelity conditional on success is at most $2^{-\alpha n}$, and the required success probability is at most $2^{-8n}$ but not exponentially small in $nL$. The cost per copy and rung is then $\Delta_\alpha/3$. For a constant success probability, the note proves only that the cost is no lower. The number $\Delta_\alpha$ is determined by the error exponent $\alpha$. It is zero for $\alpha\le1/3$ and one for $\alpha\ge\log_23$.

[Paper](papers/2026/004-many-copy-price/paper.pdf) · [Details and checks](papers/2026/004-many-copy-price/)

### MPN-005 · When success may be arbitrarily rare

**The main theorem is conditional.** It assumes theorems from two unrefereed OpenAI preprints whose proofs we have not verified. If they hold and the success probability only has to be positive, the cost halves again, to $\Delta_\alpha/6$. The number can be read off by placing the four laboratories at the corners of a rectangle with sides in the ratio 3:4 and diagonal 5.

A. Houlberg published this rectangle, and the equality of all seven cut spectra, on 14 December 2026 for a version of the problem with orthogonal labels. The paper explains the relation. Comparison with MPN-004 shows that the saving requires success probabilities that are exponentially small in $nL$.

[Paper](papers/2026/005-geometric-price/paper.pdf) · [Details and checks](papers/2026/005-geometric-price/)

### MPN-001 · Does it matter where three spins are lost?

Take many ladders. In each of them the first three laboratories lose one spin each. If the losses are on three different rungs, a single lost spin carries no information about the pairing. If they are on the same rung, the environment learns something about it.

Every run must produce an output, with infidelity at most $2^{-n/3}$. The number of copies $n$ grows first, then the length. Per copy and rung, spread losses cost at most about 0.09491 and clustered losses at least about 0.11187. The two bounds are strictly separated. The optimal values are open.

[Paper](papers/2026/001-erasure-location/paper.pdf) · [Details and checks](papers/2026/001-erasure-location/)

## Reading these results

The four ladder notes concern quantum information. Their conclusions depend on how the system is divided among laboratories, how resources are counted and what counts as success. The scripts check finite-dimensional identities and constants, and the full arguments are in the papers. To report a problem, open an issue with the note number, version and equation or page.
