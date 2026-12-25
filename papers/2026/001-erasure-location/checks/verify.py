"""Finite identities and endpoint constants for MPN-001. Python 3.11+, no packages."""
from decimal import Decimal as D, localcontext
from itertools import product

# Slots in the computational basis run in the order A, B, C, D.
MATCH = (((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2)))
BASIS = list(product((0, 1), repeat=4))


def check_local():
    # Integer amplitudes of 2*d_j. A singlet has positive coefficient at 01.
    ds = [[(x[b] - x[a]) * (x[d] - x[c]) for x in BASIS]
          for (a, b), (c, d) in MATCH]
    assert all(sum(v) == 0 for v in zip(*ds))
    for i, j in product(range(3), repeat=2):
        dot = sum(a*b for a, b in zip(ds[i], ds[j]))
        assert dot == (4 if i == j else -2)
        for r, s in product((0, 1), repeat=2):
            reduced = sum(ds[i][2*k+r]*ds[j][2*k+s] for k in range(8))
            assert 2*reduced == (dot if r == s else 0)
    # Check the frame operator on each spanning vector.
    for v in ds:
        gram = [sum(a*b for a, b in zip(v, w)) for w in ds]
        assert [sum(a*b for a, b in zip(gram, col)) for col in zip(*ds)] == [6*a for a in v]


def check_cuts():
    for j in range(3):
        v = [2*(i == j) + (i == (j+1) % 3) for i in (2, 1, 0)]
        k = (j-1) % 3
        w = [2*(i == k) + (i == (k-1) % 3) for i in (2, 1, 0)]
        assert all(a+b == 2 for a, b in zip(v, w))
        assert 2*v[1] + v[2] == (1 if j == 2 else 4)
        assert 2*w[1] + w[2] == (5 if j == 2 else 2)


def constants():
    # Exact comparison D_bin(1/18 || 1/3) < 1/3.
    assert 17**17 < 6 * 12**17 * 2**6
    with localcontext() as ctx:
        ctx.prec = 44
        lo, hi = D(0), D(1)/3
        for _ in range(110):
            x = (lo+hi)/2
            h = (x*(3*x).ln() + (1-x)*(3*(1-x)/2).ln())/D(2).ln()
            if h > D(1)/3:
                lo = x
            else:
                hi = x
        q = (lo+hi)/2
        upper, lower = D(3).sqrt()*q, D(1)/6-q
        assert upper < D(1)/9 < lower
        for label, value in [('q', q), ('spread upper', upper),
                             ('clustered lower', lower), ('gap at least', lower-upper)]:
            print(f'{label:16} {value:.10f}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable exact checks.')
    check_local()
    check_cuts()
    constants()
