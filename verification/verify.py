#!/usr/bin/env python3
"""Exact dependency-free verification of the classical three-label example."""
from fractions import Fraction as F
from itertools import product
from math import prod

# Rows x=0,y=0; x=0,y=1; x=1,y=0; x=1,y=1, labels 1,2,3.
P = tuple(tuple(F(v, 10) for v in row) for row in (
    (1, 1, 0),
    (0, 4, 4),
    (0, 4, 4),
    (1, 1, 0),
))
W = ((1, 1, 0), (0, 4, 4))
for x in (0, 1):
    assert sum(sum(P[2*x+y]) for y in (0, 1)) == 1
    for y in (0, 1):
        assert P[2*x+y] == tuple(F(v, 10) for v in W[x ^ y])

# m is specified by sorted label types; all omitted entries equal zero.
EFFECTS = {
    1: {(1,): F(1), (2,): F(1, 3)},
    2: {(1, 1): F(1), (1, 2): F(1, 2), (3, 3): F(1, 8)},
    3: {(1, 1, 1): F(1), (1, 1, 2): F(1),
        (1, 3, 3): F(11, 48), (2, 3, 3): F(1, 48)},
}
# q_h is assigned to each word of row weight h.
CERTIFICATES = {
    1: (F(4, 3), F(-1, 3)),
    2: (F(2), F(-1, 2), F(0)),
    3: (F(8, 5), F(-1, 5), F(0), F(0)),
}
LAMBDAS = {1: F(4, 3), 2: F(2), 3: F(4)}
PROBABILITIES = {1: F(4, 15), 2: F(2, 25), 3: F(4, 125)}
EXPECTED_D = {
    1: {(1,): F(4, 3), (2,): F(0), (3,): F(-4, 3)},
    2: {(1,1): F(2), (1,2): F(0), (1,3): F(-2),
        (2,2): F(-2), (2,3): F(-2), (3,3): F(0)},
    3: {(1,1,1): F(8,5), (1,1,2): F(4,5), (1,1,3): F(-4,5),
        (1,2,2): F(0), (1,2,3): F(-4,5), (1,3,3): F(0),
        (2,2,2): F(-4,5), (2,2,3): F(-4,5), (2,3,3): F(0),
        (3,3,3): F(0)},
}


def verify(k):
    rows = tuple(product((0, 1), repeat=k))
    labels = tuple(product((1, 2, 3), repeat=k))
    m = {z: EFFECTS[k].get(tuple(sorted(z)), F(0)) for z in labels}
    q = {r: CERTIFICATES[k][sum(r)] for r in rows}
    lam = LAMBDAS[k]
    p = PROBABILITIES[k]
    assert p == lam / 5**k
    assert all(F(0) <= v <= F(1) for v in m.values())

    # Reduced exact primal constraints.
    def matrix_entry(r, z):
        return prod(W[ri][zi-1] for ri, zi in zip(r, z))

    for r in rows:
        achieved = sum(matrix_entry(r, z) * m[z] for z in labels)
        assert achieved == lam, (k, r, achieved, lam)

    # Full x,y conditional probabilities, independently from reduced W.
    # Each accepted diagonal coefficient is p/2^k, and success p is
    # independent of x.  All off-diagonal input operators are killed
    # by the channel's explicit measurement of the input basis.
    for x in rows:
        achieved_total = F(0)
        for y in rows:
            accepted = sum(
                m[z] * prod(P[2*xi+yi][zi-1]
                            for xi, yi, zi in zip(x, y, z))
                for z in labels
            )
            assert accepted == p / 2**k, (k, x, y, accepted)
            achieved_total += accepted
        assert achieved_total == p

    # Exact dual certificate, computed tensor entry by tensor entry.
    assert sum(q.values()) == 1
    d = {z: sum(q[r] * matrix_entry(r, z) for r in rows)
         for z in labels}
    for z, coeff in d.items():
        assert coeff == EXPECTED_D[k][tuple(sorted(z))]
        if coeff > 0:
            assert m[z] == 1
        if coeff < 0:
            assert m[z] == 0
    upper = sum(max(F(0), c) for c in d.values())
    assert upper == lam
    assert sum(d[z] * m[z] for z in labels) == lam
    print(f"k={k}: primal={lam}, dual={upper}, optimal p={p}")


def main():
    for k in (1, 2, 3):
        verify(k)
    p1, p2, p3 = (PROBABILITIES[k] for k in (1, 2, 3))
    ratios = (p2 / p1**2, p3 / (p1*p2), p3**2 / p2**3)
    assert ratios == (F(9, 8), F(3, 2), F(2))
    assert all(r > 1 for r in ratios)
    assert p3 > p1**3
    print("strict ratios p2/p1^2, p3/(p1*p2), p3^2/p2^3 = "
          + ", ".join(map(str, ratios)))
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
