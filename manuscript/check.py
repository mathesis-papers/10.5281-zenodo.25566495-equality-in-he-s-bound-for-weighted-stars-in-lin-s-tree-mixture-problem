"""Exact checks for weighted stars. Run with Python 3.10 or later."""
from collections import Counter
from fractions import Fraction
from itertools import accumulate, combinations, combinations_with_replacement, permutations
from math import comb, factorial


def rank(columns):
    pivots = {}
    for col in columns:
        v = {i: Fraction(x) for i, x in col.items() if x}
        while v:
            i = min(v)
            x = v[i]
            if i not in pivots:
                pivots[i] = {j: y/x for j, y in v.items()}
                break
            for j, y in pivots[i].items():
                v[j] = v.get(j, 0) - x*y
                if not v[j]:
                    del v[j]
    return len(pivots)


def passes(c, a):
    for i, j in combinations(c, 2):
        if not any(a[x] + a[y] == a[i] + a[j]
                   for x, y in combinations_with_replacement(range(i+1, j), 2)):
            return False
    for i in c:
        if i+2 in c and i+4 in c:
            if len({a[k+1]-a[k] for k in range(i, i+4)}) != 1:
                return False
    return True


def test(n, palette, affine):
    m = len(palette)
    orders = list(permutations(range(n)))
    matrix = {}
    for profile in combinations_with_replacement(range(m), n):
        col = Counter()
        for order in orders:
            lengths = [palette[profile[i]] for i in order]
            col[tuple(accumulate(lengths))[1:]] += 1
        assert sum(col.values()) == factorial(n)
        matrix[profile] = col
    nullity = len(matrix) - rank(matrix.values())
    bound = comb(max(0, m-n+1), n)
    allowed = {c for c in matrix if passes(c, palette)}
    assert nullity <= len(allowed) <= bound
    assert rank(col for c, col in matrix.items() if c not in allowed) == len(matrix)-len(allowed)
    # A star's possible observations determine its multiset within the class.
    assert len({frozenset(col) for col in matrix.values()}) == len(matrix)
    for col in matrix.values():
        compressed = {}
        for row, value in col.items():
            increments = tuple(sorted(y-x for x, y in zip(row, row[1:])))
            key = (row[-1], increments)
            assert compressed.setdefault(key, value) == value
    if m >= 2*n-1:
        assert (nullity == bound) == affine
    if affine:
        vectors = []
        for b in combinations(range(m-n+1), n):
            v = Counter()
            for p in orders:
                sign = (-1)**sum(p[i] > p[j] for i, j in combinations(range(n), 2))
                v[tuple(sorted(i + b[p[i]] for i in range(n)))] += sign
            out = Counter()
            for c, mult in v.items():
                for row, count in matrix[c].items():
                    out[row] += mult*count
            assert not any(out.values()) and sum(v.values()) == 0
            vectors.append(v)
        assert rank(vectors) == len(vectors) == nullity == bound
    return len(matrix), nullity


if __name__ == '__main__':
    for n in (3, 4, 5):
        for m in range(1, 2*n+1):
            a, d = test(n, list(range(1, m+1)), True)
            _, e = test(n, [2**i for i in range(m)], False)
            assert e == 0
            print(f"n={n} m={m} profiles={a} nullity(1,...,m)={d} nullity(powers of two)={e}")

    # Translate the smallest length to 1. The spacings range independently.
    from itertools import product
    for n, m, steps in [(3, 5, 4), (3, 6, 3), (4, 7, 2), (4, 8, 2)]:
        count = maximum = 0
        for gaps in product(range(1, steps+1), repeat=m-1):
            palette = list(accumulate((1,)+gaps))
            affine = len(set(gaps)) == 1
            _, nullity = test(n, palette, affine)
            sharp = nullity == comb(m-n+1, n)
            assert sharp == affine
            count += 1
            maximum += int(sharp)
        print(f"n={n} m={m} steps=1..{steps} palettes={count} attaining_bound={maximum}")
