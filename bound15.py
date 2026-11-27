"""Check the exact universal probability bound for four blocks of sizes 3,3,4,5."""
from fractions import Fraction
from math import comb


def failure_bound(triples, fours):
    closed = {s: Fraction(15*comb(7,s//2), comb(15,s)) for s in (5,6,7)}
    other_cuts = closed[5] + closed[6] + 2*closed[7]
    p3 = Fraction(triples, comb(15,3))
    p4 = Fraction(fours, comb(15,4))
    overlap33 = p3*Fraction(max(0, triples-63), comb(12,3))
    overlap34 = p4*Fraction(max(0, triples-84), comb(11,3))
    return 2*p3 + p4 + other_cuts - overlap33 - overlap34


if __name__ == "__main__":
    # The bound is affine in the number of closed four-sets, so endpoints suffice.
    worst = max(failure_bound(a, c) for a in range(106) for c in (0,315))
    total = comb(15,3)*comb(12,3)*comb(9,4)//2
    certified = total*(1-worst)
    if (worst, certified) != (Fraction(851,858), 51450):
        raise ArithmeticError((worst, certified))
    print(f"{total} partitions, failure probability <= {worst}, "
          f"at least {certified} valid partitions")
