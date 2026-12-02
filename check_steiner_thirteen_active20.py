"""Thirteen active points with six internal exterior lines on small supports."""
import argparse
from itertools import combinations
from pathlib import Path

from check_steiner_hexagon15 import decompositions
from check_steiner_sixcycle15 import canonical_graph


def cycle_signature(pattern):
    return min(seq[i:] + seq[:i] for seq in (pattern, pattern[::-1])
               for i in range(len(seq)))


def supports(sizes, size):
    seen = set()
    for points in combinations(range(13), size):
        necklaces = []
        start = 0
        for length in sizes:
            markings = tuple(v in points for v in range(start, start + length))
            necklaces.append(cycle_signature(markings))
            start += length
        signature = (tuple(sorted(necklaces)), 12 in points)
        if signature not in seen:
            seen.add(signature)
            yield points


def residuals(base, points):
    # On the support choose the pairs left outside the six triangles.
    size = len(points)
    pairs = list(combinations(range(size), 2))
    required = {(a,b) for a,b in pairs if base[points[a]] & (1 << points[b])}
    missing = set(required)
    full = (1 << 13) - 1

    def fill(a, left):
        if a == size:
            if left:
                return
            covered = set(pairs) - missing
            if next(decompositions(covered), None) is None:
                return
            rows = [full ^ (1 << v) ^ mask for v,mask in enumerate(base)]
            for i,j in covered:
                u,v = points[i], points[j]
                rows[u] ^= 1 << v
                rows[v] ^= 1 << u
            yield tuple(rows)
            return
        degree = sum(a in e for e in missing)
        candidates = [(a,b) for b in range(a+1,size) if (a,b) not in missing]
        for extra in range(min(left, len(candidates)) + 1):
            occupied = size - 1 - degree - extra
            if occupied < 2 or occupied % 2:
                continue
            for edges in combinations(candidates, extra):
                missing.update(edges)
                yield from fill(a+1, left-extra)
                missing.difference_update(edges)

    yield from fill(0, len(pairs) - 18 - len(required))


def cycle_bases():
    for sizes in ((12,), (8,4), (6,6), (4,4,4)):
        base = [0]*13
        start = 0
        for length in sizes:
            for i in range(length):
                a = start+i
                b = start+(i+1) % length
                base[a] |= 1 << b
                base[b] |= 1 << a
            start += length
        yield sizes, base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--canonical', action='store_true', help='also identify isomorphic rows')
    mode.add_argument('--nine-supports', dest='support_size', action='store_const', const=9)
    mode.add_argument('--ten-supports', dest='support_size', action='store_const', const=10)
    mode.add_argument('--support-size', type=int, choices=range(9, 14),
                      help='write cycle masks and supports of this size for the C++ generator')
    args = parser.parse_args()
    if args.support_size:
        size = args.support_size
        with args.output.open('w') as out:
            for sizes, base in cycle_bases():
                for points in supports(sizes, size):
                    print(*base, *points, file=out)
        return

    graphs = set()
    for sizes, base in cycle_bases():
        for size in (7,8):
            for points in supports(sizes, size):
                graphs.update(residuals(base, points))
    if args.canonical:
        graphs = {canonical_graph(g) for g in graphs}
    with args.output.open('w') as out:
        for g in sorted(graphs):
            print(*g, file=out)
    print(f'{len(graphs)} distinct residual rows')


if __name__ == '__main__':
    main()
