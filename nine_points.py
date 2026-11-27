"""Exact counting on nine labelled points, using integer bit masks as subsets."""
from itertools import combinations

POINTS = range(9)
PAIRS = tuple(combinations(POINTS, 2))
TRIPLES = tuple(sum(1 << v for v in t) for t in combinations(POINTS, 3))
ALL = (1 << 9) - 1
SPLITS = tuple((a,b,ALL ^ a ^ b) for a in TRIPLES for b in TRIPLES
               if not a & b and a < b < (ALL ^ a ^ b))


def audit(bad):
    """Compare the exact square identity with a direct count of all partitions."""
    if not bad.issubset(TRIPLES):
        raise ValueError("bad triples must be three-subsets of the nine points")
    b = len(bad)
    d = [sum(bool(t & (1 << i)) for t in bad) for i in POINTS]
    residual = 0
    for i,j in PAIRS:
        mask = (1 << i) | (1 << j)
        c = sum(t & mask == mask for t in bad)
        residual += (28*c - 8*(d[i]+d[j]) + 3*b)**2
    bins = [0]*4
    for split in SPLITS:
        bins[sum(t in bad for t in split)] += 1
    margin = 19*b*b - 868*b + 23520 - 12*sum(x*x for x in d)
    if 2352*bins[0] != 28*margin + 784*bins[2] + residual:
        raise ArithmeticError("square identity disagrees with the direct count")
    return bins[0], margin


def closed_sets(matching):
    """Vertex sets having no matching edge across their cut, with one omitted vertex."""
    covered = {x for pair in matching for x in pair}
    n = 2*len(matching)+1
    missing, = set(range(n)) - covered
    subsets = {0, 1 << missing}
    for a,b in matching:
        edge = (1 << a) | (1 << b)
        subsets.update([s | edge for s in subsets])
    return subsets


def relabel(masks, vertices):
    return {t: sum(1 << v for i,v in enumerate(vertices) if t & (1 << i))
            for t in masks}
