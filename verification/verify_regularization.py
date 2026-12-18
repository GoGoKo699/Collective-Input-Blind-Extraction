"""Exact rational certificates for the binary-output three-record family."""
from fractions import Fraction as F
from math import comb, log, exp
import argparse


def all_r_upper(n, R):
    """Fractional knapsack upper on sum of all-r accepted weights."""
    cutoff = F(n) / R
    mass = F(0)
    moment = F(0)
    for b in range(n + 1):
        multiplicity = comb(n, b)
        if moment + b * multiplicity <= cutoff * (mass + multiplicity):
            mass += multiplicity
            moment += b * multiplicity
        else:
            mass += (cutoff * mass - moment) / (b - cutoff)
            break
    return mass


def greedy_certificate(n, R, A):
    """Construct a table; failure is possible in principle, never assumed away.

    Key (c,b): c labels 3, b labels 2, n-c-b labels 1.
    Each table entry applies to every string of that type.
    """
    residual = [A / R**h for h in range(n + 1)]
    table = {}
    for c in range(n + 1):
        x = residual[c]
        if x < 0:
            raise ValueError(f"Negative residual in type {c}")
        for b in range(n - c + 1):
            k = comb(n-c, b)
            v = min(F(1), x/k)
            if v:
                table[c,b] = v
                for h in range(c, min(n, c+b) + 1):
                    residual[h] -= comb(h,c)*comb(n-h,b-h+c)*v
            x -= k*v
            if not x:
                break
        if x or residual[c]:
            raise ValueError(f"Insufficient capacity in type {c}")
    return table


def verify(n, R, A, table):
    # Independent direct contraction of every row type.
    assert all(c >= 0 and b >= 0 and c+b <= n and 0 <= v <= 1
               for (c,b),v in table.items())
    for h in range(n+1):
        actual = sum(comb(h,c)*comb(n-h,b-h+c)*v
                     for (c,b),v in table.items()
                     if c <= h <= c+b)
        assert actual == A/R**h, (h, actual, A/R**h)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true", help="Also verify the 800-copy certificate")
    args = parser.parse_args()
    R = F(4)
    known = {
        1: F(4,3), 2: F(2), 3: F(4), 7: F(152,5),
        15: F(2124), 60: F(111277770811984),
        100: F(520669050053364668290200),
        200: F(996070193633931012638638526655774330821289878732),
    }
    if args.large:
        known[800] = all_r_upper(800, R)
        assert known[800] > (F(3498054, 10**7)*5)**800
        assert F(4)**4 < F(3509531, 10**7)**4 * 5**4 * 3**3
    for n,A in known.items():
        assert all_r_upper(n,R) == A
        table = greedy_certificate(n,R,A)
        verify(n,R,A,table)
        root = exp((log(A.numerator)-log(A.denominator))/n)/(float(R)+1)
        print(f"n={n}: A={A}; nonzero types={len(table)}; root={root:.12f}")
    print("Exact primal and analytic upper certificates agree in all listed cases.")


if __name__ == "__main__":
    main()
