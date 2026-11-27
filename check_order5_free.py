"""Local union bound for three five-cycles. Uses only integer arithmetic."""
from collections import Counter
from itertools import combinations, product
from cyclic import matchings


def orbit(edge):
    return min(tuple(sorted(5*(v//5)+(v+t)%5 for v in edge)) for t in range(5))


def main():
    edges = list(combinations(range(15),2))
    labels = {e:orbit(e) for e in edges}
    # Bit j of a cut label records which of the 25 partitions this edge crosses.
    crosses = {e:[0]*15 for e in edges}
    cuts = [(i,) for i in range(5)] + list(combinations(range(5),2))
    for x,y in product(range(5),repeat=2):
        block = [(v-(0,x,y)[v//5])%5 for v in range(15)]
        for i,shore in enumerate(cuts):
            for a,b in edges:
                if (block[a] in shore) != (block[b] in shore):
                    crosses[a,b][i] |= 1<<(5*x+y)

    maxima = Counter()
    full = (1<<25)-1
    for m in matchings(tuple(range(1,15))):
        if len({labels[e] for e in m}) != 7:
            continue
        good = full
        for i in range(15):
            crossed = 0
            for e in m:
                crossed |= crosses[e][i]
            good &= crossed
        profile = tuple(sum(a//5==b//5==j for a,b in m) for j in range(3))
        maxima[profile] = max(maxima[profile],25-bin(good).count("1"))
    special = maxima.pop((1,0,0))
    other = max(maxima.values())
    last = maxima[2,1,1]
    if (special,other,last)!=(9,7,5):
        raise ArithmeticError((special,other,last))
    print("Maximum exclusions: special 9, other profiles 7, residual profile (2,1,1) 5")
    print("At most 23 of the 25 invariant partitions can be excluded")


if __name__ == "__main__":
    main()
