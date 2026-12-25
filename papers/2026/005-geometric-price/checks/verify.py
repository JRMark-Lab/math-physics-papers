"""Finite checks for MPN-005. Standard library only, exact arithmetic unless
a line says float.

Checked: the singlet identities, the branch filter, the price table of the
3:4:5 rectangle, the gain inequality on an integer grid, the entropy constants,
the counting estimates, the block rounding and the truncation error.

Not checked: Hypotheses 1-3 (statements taken from unrefereed preprints),
Strassen duality, the limits n -> infinity and L -> infinity, and any explicit
protocol (the upper bound is nonconstructive).
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, dist, log2
import random

M = (((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2)))
LINKS = tuple((a, b) for a in range(4) for b in range(a+1, 4))


def amp(i, bits):
    """Amplitude of d_i on a computational string (A, B, C, D)."""
    (a, b), (c, d) = M[i]
    return Q((bits[b]-bits[a])*(bits[d]-bits[c]), 2)


STR = list(product(range(2), repeat=4))


def check_states():
    for i, j in product(range(3), repeat=2):
        g = sum(amp(i, s)*amp(j, s) for s in STR)
        assert g == (1 if i == j else Q(-1, 2))
    # Even permutations of the parties shift the coverings cyclically with no
    # sign. Odd ones reflect them with a common minus sign.
    for perm in permutations(range(4)):
        odd = sum(perm[a] > perm[b] for a, b in LINKS) % 2
        images = []
        for i in range(3):
            v = [amp(i, tuple(s[perm[k]] for k in range(4))) for s in STR]
            hit = [(j, e) for j in range(3) for e in (1, -1)
                   if v == [e*amp(j, s) for s in STR]]
            assert len(hit) == 1
            images.append(hit[0])
        assert {e for _, e in images} == {-1 if odd else 1}
        steps = {(images[(i+1) % 3][0]-images[i][0]) % 3 for i in range(3)}
        assert steps == ({2} if odd else {1})
    # Lemma 9: a product bra kills d_k and has modulus 1/2 on the others.
    for k in range(3):
        bra = tuple(0 if v in M[k][0] else 1 for v in range(4))
        assert [abs(amp(i, bra)) for i in range(3)] == [
            0 if i == k else Q(1, 2) for i in range(3)]
    # Gram data of T_i^-, and its overlap with Omega_-.
    for L in range(3, 31, 3):
        u = Q(-1, 2)**L
        z = 3*(1+2*u)
        assert (1+2*u)**2/z == (1+2*u)/3
        assert max(1+2*u, 1-u) <= 1+2*abs(u)


def v_plus(l):
    return [2*l[i]+l[(i+1) % 3] for i in range(3)]


def v_minus(l):
    return [2*l[i]+l[i-1] for i in range(3)]


def check_rectangle():
    partner = {i: next(b if a == 0 else a for a, b in M[i] if 0 in (a, b))
               for i in range(3)}
    spot = {3: (3, 0), 4: (0, 4), 5: (3, 4)}
    total = dict.fromkeys(LINKS, 0)
    for k in range(3):
        x = {0: (0, 0)}
        for step, length in enumerate((3, 4, 5)):
            x[partner[(k+step) % 3]] = spot[length]
        d = {e: int(dist(x[e[0]], x[e[1]])) for e in LINKS}
        assert all(d[e]**2 == sum((p-q)**2 for p, q in zip(x[e[0]], x[e[1]]))
                   for e in LINKS)
        l = [sum(d[tuple(sorted(e))] for e in M[i]) for i in range(3)]
        assert [l[(k+s) % 3] for s in range(3)] == [6, 8, 10]
        assert [v_plus(l)[(k+s) % 3] for s in range(3)] == [20, 26, 26]
        assert [v_minus(l)[(k+s) % 3] for s in range(3)] == [22, 22, 28]
        for e in LINKS:
            total[e] += d[e]
    assert set(total.values()) == {12}
    # K4 is the union of the two paths used for the scale inequality.
    paths = [(0, 1), (1, 2), (2, 3), (0, 2), (0, 3), (1, 3)]
    assert sorted(paths) == sorted(LINKS)


def in_cone(l):
    a, b, c = sorted(l)
    return c*c <= a*a+b*b


def check_gain():
    top = 60
    for x in range(top+1):
        for y in range(x, top+1):
            for z in range(y, top+1):
                g = min(y-x, z-y)
                if in_cone((x, y, z)):
                    assert 12*g <= x+y+z
                    if g and 12*g == x+y+z:
                        assert (x, y, z) == (3*g, 4*g, 5*g)
                if z <= x+y:              # triangle inequality only
                    assert 6*g <= x+y+z
                    if g and 6*g == x+y+z:
                        assert (x, y, z) == (g, 2*g, 3*g)
    den = 12
    types = [(a, b, den-a-b) for a in range(den+1) for b in range(den+1-a)]
    tight = 0
    for l in product(range(16), repeat=3):
        if not in_cone(l):
            continue
        vp, vm = max(v_plus(l)), v_minus(l)
        for q in types:
            gamma = sum(a*b for a, b in zip(q, vm))-den*vp       # times den
            bound = max(0, 3*max(q)-2*den)*sum(l)                # times 12 den
            assert 12*gamma <= bound
            if bound and 12*gamma == bound:
                tight += 1
                i = max(range(3), key=l.__getitem__)
                w = [l[(i+1) % 3], l[(i+2) % 3], l[i]]
                assert w[0]*4 == w[1]*3 and w[0]*5 == w[2]*3
    assert tight > 0
    # float: random points of R^3 obey the cone inequality.
    rng = random.Random(5)
    for _ in range(20000):
        x = [[rng.gauss(0, 1) for _ in range(3)] for _ in range(4)]
        l = sorted(sum(dist(x[a], x[b]) for a, b in M[i]) for i in range(3))
        assert l[2]**2 <= l[0]**2+l[1]**2+1e-9
        assert 12*min(l[1]-l[0], l[2]-l[1]) <= sum(l)+1e-9


def D(p):
    return sum(a*log2(a/b) for a, b in ((p, 1/3), (1-p, 2/3)) if a > 0)


def p_alpha(alpha):
    if alpha >= log2(3):
        return 1.0
    lo, hi = 1/3, 1.0
    for _ in range(80):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if D(mid) <= alpha else (lo, mid)
    return lo


def check_entropy():
    # D(2/3 || 1/3) = (2/3) log 2 + (1/3) log(1/2) = 1/3 exactly.
    assert Q(2, 3)/Q(1, 3) == 2 and Q(1, 3)/Q(2, 3) == Q(1, 2)
    assert Q(2, 3)-Q(1, 3) == Q(1, 3)
    # float: tabulated values
    assert abs(p_alpha(1/3)-2/3) < 1e-9 and abs(D(1.0)-log2(3)) < 1e-12
    grid = [p_alpha(k/50) for k in range(1, 100)]
    assert all(a <= b for a, b in zip(grid, grid[1:]))
    assert abs(3.5*log2(3)-5.547) < 1e-3
    assert 5+1.75*log2(3) < 7.8 and 18+3*log2(3) < 22.8
    assert 33 < 6*3.5*log2(3) < 34
    for alpha in (0.2, 1/3, 0.5, 1.0, 1.5, 2.0):
        p = p_alpha(alpha)
        print(f"  alpha={alpha:.3f}  p_alpha={p:.4f}  "
              f"Delta/6={max(0, 3*p-2)/6:.4f}")


def check_counting():
    for n in range(1, 61):
        for s in range(-(-n//3), n+1):
            r = Q(s**s*(n-s)**(n-s), n**n)       # 2^{-nD} = 2^{n-s}/(3^n r)
            assert comb(n, s)*r*(n+1) >= 1       # type-class lower bound
            tail = sum(comb(n, j)*2**(n-j) for j in range(s, n+1))
            assert tail*r <= 2**(n-s)            # Chernoff bound


def check_blocks():
    for b in range(3, 8):
        for n in (b*b, b*b+1, b*b+b-1, 2*b*b+3):
            t = n//b
            assert b*t <= n < (b+1)*t
            for k0 in range(n+1):
                for k1 in range(n-k0+1):
                    k = (k0, k1, n-k0-k1)
                    a = [x//t for x in k]
                    bb = sum(a)
                    assert b-2 <= bb <= b
                    assert 0 <= n-bb*t < b+2*t
                    assert max(a)*n*(b-2) <= max(k)*(b+1)*bb
    # Budget: ceil(m r/12)+2 pays m r Sigma/12 + 4 when Sigma >= 2.
    for m in range(1, 40):
        for r in (Q(j, 10) for j in range(11)):
            N = -((-m*r/12)//1)+2
            for sigma in (Q(2), Q(5, 2), Q(6)):
                assert m*r*sigma/12+4 <= N*sigma
            assert 6*N <= m*r/2+18


def check_truncation():
    """Exact infidelity of truncated words from the Gram matrix, L=3."""
    L, u = 3, Q(-1, 2)**3
    rho = (1+2*abs(u))/(1+2*u)
    for n in range(1, 5):
        words = list(product(range(3), repeat=n))
        gram = {(x, y): u**sum(a != b for a, b in zip(x, y))
                for x in words for y in words}
        full = sum(gram.values())
        assert full == (3*(1+2*u))**n
        for cap in range(n):
            keep = [w for w in words if max(map(w.count, range(3))) <= cap]
            if not keep:
                continue
            norm = sum(gram[x, y] for x in keep for y in keep)
            over = sum(gram[x, y] for x in keep for y in words)
            infid = 1-over**2/(norm*full)
            assert 0 <= infid <= rho**n*Q(len(words)-len(keep), 3**n)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    for f in (check_states, check_rectangle, check_gain, check_entropy,
              check_counting, check_blocks, check_truncation):
        f()
        print("ok", f.__name__)
    print("Not checked: Hypotheses 1-3, Strassen duality, the limits, "
          "or any explicit protocol.")
