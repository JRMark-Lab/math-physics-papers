"""Finite checks for MPN-004. Standard library only; run python -I -B checks/verify.py.

Exact (integers and fractions): singlet overlaps, symmetries, branch ranks on the
three matching cuts, filter amplitudes, measurement slots, the inequality of
Lemma 3, the assignment of Lemma 5 with all routing loads, total cost, counting
bounds, Gram sums for small n, success probabilities, truncation error, and the
constants in Theorems 2 and 4. Floating point is used only for the corollary and
the monotonicity of D.

Not checked: the operator argument for general protocols, the coherence of the
label-controlled instruments as a whole, and the limits n -> infinity, L -> infinity.
Those rest on the proofs in the paper.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, isclose, log2
from operator import ne

PAIRS = (((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2)))
BITS = list(product(range(2), repeat=4))


def amp(i, b):
    (p, q), (r, s) = PAIRS[i]
    return Q((b[q]-b[p])*(b[s]-b[r]), 2)


def rank(rows):
    rows, r = [list(x) for x in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r+1, len(rows)):
            f = rows[i][c]/rows[r][c]
            rows[i] = [x-f*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def check_rung():
    for i, j in product(range(3), repeat=2):
        assert sum(amp(i, b)*amp(j, b) for b in BITS) == (1 if i == j else Q(-1, 2))
    for b in BITS:
        a, x, y, z = b
        assert sum(amp(j, b) for j in range(3)) == 0
        for j in range(3):
            assert amp(j, (a, x, z, y)) == -amp(-j % 3, b)
            assert amp(j, (a, y, z, x)) == amp((j+1) % 3, b)
    for i, c in product(range(3), repeat=2):
        side = PAIRS[c][0]
        rest = [v for v in range(4) if v not in side]
        mat = []
        for u in product(range(2), repeat=2):
            row = []
            for v in product(range(2), repeat=2):
                b = [0]*4
                b[side[0]], b[side[1]], b[rest[0]], b[rest[1]] = *u, *v
                row.append(amp(i, b))
            mat.append(row)
        gram = [[sum(x*y for x, y in zip(p, q)) for q in mat] for p in mat]
        assert rank(mat) == (1 if i == c else 4)
        if i != c:  # flat spectrum
            assert all(gram[p][q] == (Q(1, 4) if p == q else 0)
                       for p, q in product(range(4), repeat=2))
    for keep in range(3):
        tests = [tuple(int(v not in PAIRS[i][0]) for v in range(4))
                 for i in range(3) if i != keep]
        for i in range(3):
            z = amp(i, tests[0])*amp(i, tests[1])
            assert abs(z) == (Q(1, 4) if i == keep else 0)


def check_slots():
    # Swap: contracting two pairs Phi+ with a Bell bra on the inner halves gives
    # the outer vector bell(a, d)/2, where Phi+ is written as delta(a, d).
    # The Pauli correction must restore delta(a, d) with amplitude 1/2.
    for flip, phase in product(range(2), repeat=2):
        def bell_bra(a, b):
            return int(b == a ^ flip)*(-1)**(a*phase)
        for a, d in product(range(2), repeat=2):
            outer = sum(Q(int(a == b)*bell_bra(b, c)*int(c == d), 2)
                        for b, c in product(range(2), repeat=2))
            assert outer == Q(bell_bra(a, d), 2)
            fixed = (-1)**(a*phase)*Q(bell_bra(a, d ^ flip), 2)
            assert fixed == Q(int(a == d), 2)
        # Disposal: Z result `flip`, X result `phase`: amplitude (-1)^{zx}/2.
        assert Q((-1)**(flip*phase), 2)**2 == Q(1, 4)
    # Each block of a slot instrument is complete: active bases are orthonormal,
    # inactive blocks have omega operators I/sqrt(omega).
    bell = [[int(b == a ^ f)*(-1)**(a*p) for a in range(2) for b in range(2)]
            for f in range(2) for p in range(2)]
    for x, y in product(range(4), repeat=2):
        assert sum(v[x]*v[y] for v in bell) == (2 if x == y else 0)


def types(n):
    return [(a, b, n-a-b) for a in range(n+1) for b in range(n+1-a)]


def src(g):
    return [2*g[c]+g[c-1] for c in range(3)]


def tgt(f):
    return [2*f[c]+f[(c+1) % 3] for c in range(3)]


def check_converse(nmax):
    for n in range(1, nmax+1):
        for g, f in product(types(n), repeat=2):
            s, t = src(g), tgt(f)
            r = [a-b for a, b in zip(s, t)]
            assert sum(s) == sum(t) == 3*n
            for k in range(3):
                assert s[k]-s[(k+1) % 3] == n-3*g[(k+1) % 3]
                assert t[k]-t[(k+1) % 3] == 3*f[k]-n
                assert 2*r[(k+1) % 3]+r[(k+2) % 3] >= 3*f[k]-2*n
    # All ways of spending B units on the three matchings, all types, m = 1, 2.
    for n, m in product(range(1, 5), (1, 2)):
        ts = types(n)
        for e in product(range(5), repeat=3):
            total = sum(e)
            b = [total-e[c] for c in range(3)]
            good = [k for k in range(3) if 2*b[(k+1) % 3]+b[(k+2) % 3] <= 2*total]
            assert good
            k = good[0]
            for g, f in product(ts, repeat=2):
                r = [m*(x-y) for x, y in zip(src(g), tgt(f))]
                w = Q(m*(3*f[k]-2*n)-total, 3)
                assert max(r[c]-Q(b[c], 2) for c in range(3)) >= w


def assign(a, big):
    """Source counts for target counts a, with total 3*big."""
    q = max(0, max(a)-2*big)
    if q == 0:
        return [2*big-a[(j-1) % 3] for j in range(3)], 0, None
    k = a.index(2*big+q)
    g = [0]*3
    g[(k+2) % 3] = 2*big-a[(k+1) % 3]
    g[k] = big+a[(k+1) % 3]
    return g, q, k


def check_budget(big, m, cap):
    """Every kept type at nu=3*big copies; cap = largest allowed letter count."""
    nu = 3*big
    kept = [a for a in types(nu) if max(a) <= cap]
    dmax = m*max(assign(a, big)[1] for a in kept)
    ee = (dmax+2)//2  # ceil((dmax+1)/2)
    assert 2*ee >= dmax+1 and 2*ee <= dmax+2
    for a in kept:
        g, q, k = assign(a, big)
        assert min(g) >= 0 and sum(g) == nu
        have, need = [m*x for x in src(g)], [m*x for x in tgt(a)]
        # two rungs per copy are measured, 2*nu+ee pairs are prepaid per edge
        rem = [have[c]-2*g[c]+2*nu+ee-need[c] for c in range(3)]
        d = m*q
        if q == 0:
            assert have == need and min(rem) >= 0
            continue
        assert [have[c]-need[c] for c in range(3)] == [
            -2*d if c == k else d for c in range(3)]
        assert all(rem[c] >= d+ee for c in range(3) if c != k)
        assert rem[k] >= ee-2*d
        r = max(0, 2*d-ee)
        hi, lo = (r+1)//2, r//2
        # edges ig, jh lie in one matching and gj, ih in the other
        assert hi+lo == r and max(2*hi, 2*lo, r) <= d+ee
    # 3^nu <= 2^bits; label register sent to three laboratories
    size = sum(comb(nu, a[0])*comb(nu-a[0], a[1]) for a in kept)
    bits = (size-1).bit_length()
    total = 3*bits+6*(2*nu+ee)
    assert total <= 3*dmax+17*nu+9
    assert 3*dmax == m*max(0, 3*max(max(a) for a in kept)-2*nu)


def power_d(a, n):
    """Exact 2^{-n D(a/n)} for the reference bias 1/3."""
    v = Q(1)
    if a:
        v *= Q(n, 3*a)**a
    if a < n:
        v *= Q(2*n, 3*(n-a))**(n-a)
    return v


def check_counting(nmax):
    for n in range(1, nmax+1):
        for a in range(-(-n//3), n+1):
            tail = sum(comb(n, j)*2**(n-j) for j in range(a, n+1))
            assert Q(tail, 3**n) <= power_d(a, n)
            assert Q(comb(n, a)*2**(n-a), 3**n) >= power_d(a, n)/(n+1)


def distances(xs, ys, n):
    """Number of pairs of words at each Hamming distance."""
    hist = [0]*(n+1)
    for x in xs:
        for y in ys:
            hist[sum(map(ne, x, y))] += 1
    return hist


def check_gram():
    for big in (1, 2):
        n = 3*big
        words = list(product(range(3), repeat=n))
        for cap in range(2*big, n+1):
            s = [w for w in words if max(map(w.count, range(3))) <= cap]
            c = [w for w in words if max(map(w.count, range(3))) > cap]
            hs, hc, hx = distances(s, s, n), distances(c, c, n), distances(s, c, n)
            for m in range(1, 6):
                u = Q(-1, 2)**(3*m)
                z = 3+6*u
                ns, nc, x = (sum(k*u**h for h, k in enumerate(v)) for v in (hs, hc, hx))
                full = ns+nc+2*x
                assert full == z**n
                assert ns >= (1-2*abs(u))**n*len(s)
                prob = (1/(16*z))**n*ns/len(s)**2
                assert prob >= Q(1, 2**(8*n))
                if not c:
                    assert prob == Q(1, 144**n)
                    continue
                assert nc <= (1+2*abs(u))**n*len(c)
                infid = 1-(ns+x)**2/(ns*full)
                assert 0 <= infid <= nc/full
                assert Q(len(c), 3**n) <= 3*power_d(cap, n)


def check_constants():
    for m in range(1, 200):
        u = Q(-1, 2)**(3*m)
        z = 3+6*u
        assert 3/(1+2*u) <= 4 and z <= 3*(1+2*abs(u))
        assert (1-2*abs(u))/(48*z) >= Q(1, 240) > Q(1, 256)
        kappa2 = (1+2*u)/3
        assert (1+2*u)**2/z == kappa2
        assert 9/(z*kappa2) == (3/(1+2*u))**2
        assert (1/(16*z))*(z/9) == Q(1, 144)
    assert 3**100 < 2**159  # log2(3) < 1.59, so 12 + 3 log2(3) < 17

    def dd(p):
        return p*log2(3*p)+((1-p)*log2(1.5*(1-p)) if p < 1 else 0)
    assert isclose(dd(2/3), 1/3) and isclose(dd(1), log2(3)) and abs(dd(1/3)) < 1e-14
    grid = [1/3+2*i/3000 for i in range(1001)]
    assert all(dd(a) < dd(b) for a, b in zip(grid, grid[1:]))
    # Corollary: leading part of the finite bound with L=3m, n and m large.
    n, m = 10**9, 10**6
    for p in (.7, .8, .9, 1.):
        for frac in (0., .3, .5, .9):
            c = frac*(3*p-2)/3
            exponent = 2/3*(n*m*(3*p-2)-6*n-6-c*n*3*m)/(3*n*m)
            assert isclose(exponent, 2/3*((3*p-2)/3-c), abs_tol=1e-5)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable the checks.')
    check_rung()
    check_slots()
    check_converse(12)
    for big in range(1, 11):
        for m in range(1, 11):
            for cap in range(2*big, 3*big+1):
                check_budget(big, m, cap)
    check_counting(60)
    check_gram()
    check_constants()
    print('OK: rung identities, filter, slots, cut inequality for n<=12,')
    print('    all types and routes for nu=3..30 and m=1..10, counting for n<=60,')
    print('    Gram sums and success probabilities for n=3,6, constants')
