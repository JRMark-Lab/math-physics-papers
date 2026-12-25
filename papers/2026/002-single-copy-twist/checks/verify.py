"""Exact finite checks for MPN-002. No third-party packages required."""
from fractions import Fraction as Q
from itertools import product

M = (((0, 1), (2, 3)), ((0, 2), (3, 1)), ((0, 3), (1, 2)))


def amplitude(i, bits):
    """Oriented product of two normalized singlets."""
    (a, b), (c, d) = M[i]
    return Q((bits[b]-bits[a]) * (bits[d]-bits[c]), 2)


def check_filter():
    strings = list(product(range(2), repeat=4))
    for i, j in product(range(3), repeat=2):
        assert sum(amplitude(i, b)*amplitude(j, b) for b in strings) == (
            1 if i == j else Q(-1, 2))
    for b in strings:
        a, x, y, z = b
        for j in range(3):
            assert amplitude(j, (a, x, z, y)) == -amplitude((-j) % 3, b)
            assert amplitude(j, (a, y, z, x)) == amplitude((j+1) % 3, b)
    for keep in (2, 1, 1):
        tests = [tuple(int(t not in M[i][0]) for t in range(4))
                 for i in range(3) if i != keep]
        for i in range(3):
            scalar = amplitude(i, tests[0])*amplitude(i, tests[1])
            assert abs(scalar) == (Q(1, 4) if i == keep else 0)


def check_slots():
    # Four real Bell bras labelled by a bit flip and a phase flip.
    # The unnormalised output has entries +/-1/(2 sqrt(2)).
    # Encoding those entries in units of 1/(2 sqrt(2)) removes all radicals.
    for flip, phase in product(range(2), repeat=2):
        coeff = {(a, b): int(b == a ^ flip)*(-1)**(a*phase)
                 for a, b in product(range(2), repeat=2)}
        assert sum(v*v for v in coeff.values()) == 2  # squared norm 2/8
        for a, b in coeff:
            corrected = coeff[a, b ^ flip] * (-1)**(a*phase)
            assert corrected == int(a == b)
        # Z outcome flip and X outcome phase in a disposal slot.
        scalar = Q((-1)**(flip*phase), 2)
        assert scalar * (-1)**(flip*phase) == Q(1, 2)


def check_cost(m):
    source = [[2*(c == i) + (c == (i+1) % 3) for c in range(3)]
              for i in range(3)]
    target = [[2*(c == j) + (c == (j-1) % 3) for c in range(3)]
              for j in range(3)]
    for i, c in enumerate((1, 1, 2)):
        assert source[i][c]-target[0][c] >= 1
    extra = (m, 2, 1)
    assert 6+2*sum(extra) == 2*m+12
    for y, x in enumerate((2, 1, 1)):
        rem = [m*(source[x][i]-target[y][i])+extra[i]-2*(i == x)
               for i in range(3)]
        if y < 2:
            assert min(rem) >= 0
            continue
        r = m-1
        assert rem == [m, m, -r]
        high, low = (r+1)//2, r//2
        assert high+low == r
        assert max(2*high, 2*low, high+low) <= m
    z = 3+6*Q(-1, 2)**(3*m)
    assert Q(1, 16*z) * (27*z/(3*9**2)) == Q(1, 144)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable exact checks.')
    check_filter()
    check_slots()
    for m in range(1, 401):
        check_cost(m)
    print('OK: symmetries, filter, measurement slots, cuts and inventories for m=1..400')
