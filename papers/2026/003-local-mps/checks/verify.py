"""Finite checks for MPN-003. Standard library only.

Exact rational arithmetic: the constants in the proof of the criterion.
Floating point (tolerance 1e-9): the ordered projection identity, the block
map identities and the relative operator bound on pseudo-random six-qubit
states, and the free-fermion statements on small instances.

Not checked: the two cited lemmas for gapped chains, the limits N -> infinity
and D -> infinity, and the general inequalities themselves.
"""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, log, pi, sin, sqrt
import random

EPS = 1e-9


# ---------- small dense linear algebra ----------
def mul(A, B):
    Bt = list(zip(*B))
    return [[sum(x*y for x, y in zip(r, c)) for c in Bt] for r in A]


def tp(A):
    return [list(c) for c in zip(*A)]


def eigh(A):
    """Jacobi eigenvalues and eigenvectors of a real symmetric matrix."""
    n = len(A)
    A = [r[:] for r in A]
    V = [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(60):
        if sum(A[i][j]**2 for i in range(n) for j in range(i)) < 1e-30:
            break
        for p in range(n):
            for q in range(p+1, n):
                if abs(A[p][q]) < 1e-300:
                    continue
                t = (A[q][q]-A[p][p])/(2*A[p][q])
                t = (1 if t >= 0 else -1)/(abs(t)+sqrt(t*t+1))
                c = 1/sqrt(t*t+1)
                s = t*c
                for k in range(n):
                    x, y = A[k][p], A[k][q]
                    A[k][p], A[k][q] = c*x-s*y, s*x+c*y
                for k in range(n):
                    x, y = A[p][k], A[q][k]
                    A[p][k], A[q][k] = c*x-s*y, s*x+c*y
                for k in range(n):
                    x, y = V[k][p], V[k][q]
                    V[k][p], V[k][q] = c*x-s*y, s*x+c*y
    order = sorted(range(n), key=lambda i: -A[i][i])
    return [A[i][i] for i in order], [[V[k][i] for k in range(n)]
                                      for i in order]


def norm2(v):
    return sum(x*x for x in v)


def close(u, v):
    return max(abs(x-y) for x, y in zip(u, v)) < EPS


# ---------- constants of the criterion ----------
def check_constants():
    # each bound divided by its leading power of z is increasing in z,
    # so z = 1/50 is the worst case; sqrt(1+t) <= 1+t/2 is used throughout
    for z in (Q(1, 50), Q(1, 100), Q(1, 10**4), Q(1, 10**8)):
        assert z**4 + 4*z*(1+z**4/2) + 4*z**2 <= Q(41, 10)*z
        eta = Q(41, 10)*z
        assert 2*(((1+eta)/(1-eta))**2-1) == 8*eta/(1-eta)**2 <= 39*z
        for k in (1, 2, 3, 10, 1000):
            ell = 1/z            # largest length allowed by the hypothesis
            zeta = (k+4*ell)*z**5 + (k+1)*z*(1+z**8/2)
            assert zeta <= Q(201, 100)*k*z
            assert 39*z + 4*zeta <= 50*k*z


def check_geometry():
    for ell in range(1, 7):
        for N in range(1, 40):
            if N < 2*ell:
                blocks = [N]
            else:
                blocks = [ell]*(N//ell-1) + [ell+N % ell]
            assert sum(blocks) == N and max(blocks) <= max(2*ell-1, 1)
            ends = [0]
            for b in blocks:
                ends.append(ends[-1]+b)
            for k in range(1, N+1):
                for i in range(N-k+1):
                    l = max(e for e in ends if e <= i)
                    r = min(e for e in ends if e >= i+k)
                    assert r-l <= k+4*ell
                    assert sum(l <= e <= r for e in ends) <= k+1


# ---------- canonical MPS of a small state ----------
class Chain:
    def __init__(self, psi, n):
        self.n, self.psi = n, psi
        self.p, self.L, self.R = [[1.0]], [[[1.0]]], [[psi]]
        for j in range(1, n):
            w = 2**(n-j)
            rows = [psi[i*w:(i+1)*w] for i in range(2**j)]
            small = rows if j <= n-j else tp(rows)
            val, vec = eigh(mul(small, tp(small)))
            good = [i for i, v in enumerate(val) if v > 1e-13]
            val, vec = [val[i] for i in good], [vec[i] for i in good]
            other = mul(vec, small)
            other = [[x/sqrt(v) for x in o] for o, v in zip(other, val)]
            self.p.append(val)
            self.L.append(vec if j <= n-j else other)
            self.R.append(other if j <= n-j else vec)
        self.p.append([1.0])
        self.L.append([psi])
        self.R.append([[1.0]])

    def X(self, i, a, b):
        """Site vector X^i_{ab} = (<L^{i-1}_a| x I)|L^i_b>."""
        La, Lb = self.L[i-1][a], self.L[i][b]
        return [sum(La[x]*Lb[2*x+s] for x in range(len(La)))
                for s in range(2)]

    def contract(self, l, r, K):
        """Vectors Y_{eb} on sites l+1..r with inner labels in K."""
        out = {(e, e): [1.0] for e in K[l]}
        for i in range(l+1, r+1):
            new = {}
            for e in K[l]:
                for b in K[i]:
                    v = [0.0]*2**(i-l)
                    for a in K[i-1]:
                        if (e, a) in out:
                            u, x = out[e, a], self.X(i, a, b)
                            for t in range(len(u)):
                                v[2*t] += u[t]*x[0]
                                v[2*t+1] += u[t]*x[1]
                    new[e, b] = v
            out = new
        return out

    def project(self, j, K, v):
        """Apply Pi_j to a vector on the full chain."""
        w = 2**(self.n-j)
        out = [0.0]*len(v)
        for a in K[j]:
            La = self.L[j][a]
            c = [sum(La[x]*v[x*w+y] for x in range(2**j)) for y in range(w)]
            for x in range(2**j):
                for y in range(w):
                    out[x*w+y] += La[x]*c[y]
        return out


def kron(*vs):
    out = [1.0]
    for v in vs:
        out = [x*y for x in out for y in v]
    return out


def reduced(v, l, r, n):
    A, S, B = 2**l, 2**(r-l), 2**(n-r)
    M = [[v[(a*S+s)*B+b] for a in range(A) for b in range(B)]
         for s in range(S)]
    return mul(M, tp(M))


def block_map(ch, m, l, K):
    """Matrix of M_B: rows label pairs (e,b), columns block sites."""
    Y = ch.contract(m, l, K)
    return [[x/sqrt(ch.p[m][e]) for x in Y[e, b]] for e in K[m] for b in K[l]]


def check_state(seed):
    rng = random.Random(seed)
    n = 6
    # weak coupling to a product background gives decaying Schmidt weights
    psi = [rng.gauss(0, 1)*0.35**bin(i ^ (i >> 1)).count("1")
           for i in range(2**n)]
    s = sqrt(norm2(psi))
    ch = Chain([x/s for x in psi], n)
    size = [1, 2, 2, 3, 2, 2, 1]
    K = [list(range(min(size[j], len(ch.p[j])))) for j in range(n+1)]
    w = [1-sum(ch.p[j][a] for a in K[j]) for j in range(n+1)]
    # full contraction reproduces psi
    full = [list(range(len(p))) for p in ch.p]
    assert close(ch.contract(0, n, full)[0, 0], ch.psi)
    hat = ch.contract(0, n, K)[0, 0]
    # ordered projection identity and its error bound, for all l < r
    for l, r in ((l, r) for r in range(1, n+1) for l in range(r)):
        v = ch.psi
        for j in range(r, l-1, -1):
            v = ch.project(j, K, v)
        Y = ch.contract(l, r, K)
        rhs = [0.0]*2**n
        for (e, b), y in Y.items():
            t = kron(ch.L[l][e], y, ch.R[r][b])
            for i, x in enumerate(t):
                rhs[i] += sqrt(ch.p[r][b])*x
        assert close(v, rhs)
        err = sqrt(norm2([x-y for x, y in zip(v, ch.psi)]))
        assert err <= sum(sqrt(max(x, 0)) for x in w[l:r+1])+EPS
        if (l, r) == (0, n):
            assert close(v, hat)
    # A^dagger A is the transposed exterior density matrix
    m, l = 2, 4
    A = {(e, b): [sum(ch.L[m][e][x]*ch.psi[(x*4+s)*4+y]*ch.R[l][b][y]
                      for x in range(4) for y in range(4)) for s in range(4)]
         for e in K[m] for b in K[l]}
    for (e, b), (f, c) in product(A, repeat=2):
        g = sum(x*y for x, y in zip(A[e, b], A[f, c]))
        h = 0.0
        for s in range(4):
            u = [sum(ch.L[m][q[0]][x]*ch.R[l][q[1]][y]*ch.psi[(x*4+s)*4+y]
                     for x in range(4) for y in range(4))
                 for q in ((e, b), (f, c))]
            h += u[0]*u[1]
        assert abs(g-h) < EPS
    # relative operator bound for two block patterns and all block unions S
    for ends, size in (((0, 2, 4, 6), (1, 1, 2, 2, 2, 1, 1)),
                       ((0, 1, 2, 3, 4, 5, 6), (1, 2, 2, 3, 3, 2, 1))):
        K = [list(range(min(size[j], len(ch.p[j])))) for j in range(n+1)]
        hat = ch.contract(0, n, K)[0, 0]
        for i, j in ((i, j) for j in range(1, len(ends)) for i in range(j)):
            check_sandwich(ch, K, hat, ends, i, j)


def check_sandwich(ch, K, hat, ends, i, j):
    n, l, r = ch.n, ends[i], ends[j]
    v = ch.psi
    for c in range(r, l-1, -1):
        v = ch.project(c, K, v)
    lo = hi = 1.0
    if i > 0:           # left neighbour block and the far left network
        m = ends[i-1]
        M = block_map(ch, m, l, K)
        val = eigh(mul(M, tp(M)))[0]
        far = ch.contract(0, m, K)
        c = sum(ch.p[m][e]*norm2(far[0, e]) for e in K[m])
        lo, hi = lo*c*val[-1], hi*c*val[0]
    if j < len(ends)-1:  # right neighbour block and the far right network
        m = ends[j+1]
        M = block_map(ch, r, m, K)
        val = eigh(mul(M, tp(M)))[0]
        far = ch.contract(m, n, K)
        c = sum(norm2(far[e, 0]) for e in K[m])
        lo, hi = lo*c*val[-1], hi*c*val[0]
    assert lo > -EPS
    s0, s1 = reduced(v, l, r, n), reduced(hat, l, r, n)
    dif = [[y-lo*x for x, y in zip(p, q)] for p, q in zip(s0, s1)]
    assert eigh(dif)[0][-1] > -EPS
    dif = [[hi*x-y for x, y in zip(p, q)] for p, q in zip(s0, s1)]
    assert eigh(dif)[0][-1] > -EPS
    if lo > EPS:        # trace-norm bound for the normalized states
        t0, t1 = (sum(s[q][q] for q in range(len(s))) for s in (s0, s1))
        dif = [[y/t1-x/t0 for x, y in zip(p, q)] for p, q in zip(s0, s1)]
        assert sum(map(abs, eigh(dif)[0])) <= 2*(hi/lo-1)+EPS


# ---------- alternating XX chain ----------
def binom(a, n):
    out = 1.0
    for i in range(n):
        out *= (a-i)/(i+1)
    return out


def fourier(n):
    """Coefficient of z^n in (1+z/2)^(1/2) (1+1/(2z))^(-1/2)."""
    return sum(binom(.5, i)*binom(-.5, i-n)*.5**(2*i-n)
               for i in range(max(n, 0), max(n, 0)+45))


def moment(n, steps=4000):
    """Integral of t^(n-1) w(t), with t = sin^2(theta)/2."""
    tot = 0.0
    for i in range(steps):
        th = (i+.5)*pi/2/steps
        t = sin(th)**2/2
        # w(t) dt with the end-point singularity cancelled
        tot += t**(n-1)*sqrt(t*(2-t))*sin(th)/pi
    return tot*pi/2/steps


def check_symbol():
    f = {n: fourier(n) for n in range(-30, 31)}
    for n in range(1, 13):
        assert abs(f[-n]-(-1)**n*moment(n)) < 1e-7
    assert abs(sum(x*x for x in f.values())-1) < 1e-9       # |f| = 1
    for R in range(1, 8):
        F = [[f[i-j] for j in range(R)] for i in range(R)]
        top = eigh(mul(tp(F), F))[0][0]
        s = (1-sqrt(top))/2
        assert s >= 21.0**(-4*R)/(2*R)**4
        G = [[moment(i+j+1, 1000) for j in range(R)] for i in range(R)]
        if R <= 5:
            g = eigh(G)[0][-1]
            assert g >= 21.0**(2-2*R)/(24*R*R)
            assert top <= 1-g*g+1e-7


def hopping(N):
    h = [[0.0]*N for _ in range(N)]
    for j in range(N-1):
        h[j][j+1] = h[j+1][j] = 2.0 if j % 2 == 0 else 1.0
    return h


def apply_H(v, N):
    out = [0.0]*len(v)
    for j in range(N-1):
        J = 2.0 if j % 2 == 0 else 1.0
        a, b = 1 << (N-1-j), 1 << (N-2-j)
        for i, x in enumerate(v):
            if bool(i & a) != bool(i & b):
                out[i ^ a ^ b] += J*x
    return out


def check_chain():
    N = 6
    val, vec = eigh(hopping(N))
    neg = [i for i in range(N) if val[i] < 0]
    assert len(neg) == N//2 and min(map(abs, val)) >= 1-EPS
    E0 = sum(val[i] for i in neg)
    P = [[sum(vec[i][x]*vec[i][y] for i in neg) for y in range(N)]
         for x in range(N)]
    # ground vector by shifted power iteration; compare energy and spectra
    rng = random.Random(3)
    v = [rng.gauss(0, 1) for _ in range(2**N)]
    for _ in range(500):
        Hv = apply_H(v, N)
        v = [8*x-y for x, y in zip(v, Hv)]
        s = sqrt(norm2(v))
        v = [x/s for x in v]
    assert abs(sum(x*y for x, y in zip(v, apply_H(v, N)))-E0) < 1e-9
    ch = Chain(v, N)
    for j in range(1, N):
        lam = eigh([r[:j] for r in P[:j]])[0]
        spec = [1.0]
        for x in lam:
            spec = [q*y for q in spec for y in (x, 1-x)]
        spec = sorted(spec, reverse=True)
        for a, b in zip(ch.p[j], spec):
            assert abs(a-b) < 1e-8
        assert sum(spec[len(ch.p[j]):]) < 1e-9
    # energy bound for product states (D=1) with one-cell windows (R=1)
    bound = 0.0
    for c in range(0, N, 2):
        lam = eigh([r[c:c+2] for r in P[c:c+2]])[0]
        bound += min(min(lam), 1-max(lam))**3
    assert bound > 0
    best = 1e9
    for trial in range(300):
        th = [rng.uniform(0, 2*pi) for _ in range(N)]
        if trial == 0:
            th = [(-1)**j*pi/4 for j in range(N)]
        u = kron(*[[cos(t), sin(t)] for t in th])
        best = min(best, sum(x*y for x, y in zip(u, apply_H(u, N)))-E0)
    assert best >= bound


def check_counting():
    # number of finite sets of positive integers with sum at most T
    top = 60
    count = [1]+[0]*top
    for i in range(1, top+1):
        for t in range(top, i-1, -1):
            count[t] += count[t-i]
    tot = 0
    for T in range(top+1):
        tot += count[T]
        assert log(tot) <= 2*sqrt(T)+1e-12


if __name__ == "__main__":
    assert __debug__, "run without -O"
    check_constants()
    check_geometry()
    for seed in range(6):
        check_state(seed)
    check_symbol()
    check_chain()
    check_counting()
    print("MPN-003: all finite checks passed")
