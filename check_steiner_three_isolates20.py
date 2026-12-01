"""Generate 48-edge residual graphs on twelve active points with an exterior completion."""
import argparse
from itertools import combinations
from pathlib import Path

from check_steiner_sixcycle15 import canonical_graph

FULL = (1 << 12) - 1


def cycle_sizes(points, largest=12):
    if not points:
        yield ()
    for size in range(4, min(points, largest) + 1, 2):
        for rest in cycle_sizes(points-size, size):
            yield (size,) + rest


def three_matchings(path_size):
    # A path uses points 1 through path_size. Point 0 is their common omission.
    # Without a path all twelve points belong to alternating cycles.
    start = path_size + 1 if path_size else 0
    for sizes in cycle_sizes(12-start):
        rows = [0]*12

        def toggle(a, b):
            rows[a] ^= 1 << b
            rows[b] ^= 1 << a

        for a in range(1, path_size):
            toggle(a, a+1)
        offset = start
        for size in sizes:
            for i in range(size):
                toggle(offset+i, offset+(i+1) % size)
            offset += size

        def match(left):
            if not left:
                yield tuple(FULL ^ (1 << i) ^ row for i, row in enumerate(rows))
                return
            bit = left & -left
            a = bit.bit_length()-1
            rest = left ^ bit
            choices = rest & ~rows[a]
            while choices:
                other = choices & -choices
                choices ^= other
                b = other.bit_length()-1
                toggle(a, b)
                yield from match(rest ^ other)
                toggle(a, b)

        omitted = (1 << 1) | (1 << path_size) if path_size else 0
        yield from match(FULL ^ omitted)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    triangle_on_isolates = {canonical_graph(g) for g in three_matchings(0)}
    bases = {canonical_graph(g) for size in range(3, 12, 2) for g in three_matchings(size)}
    triangle_on_active = set()
    for base in bases:
        for a,b,c in combinations(range(12), 3):
            if not (base[a] >> b & base[a] >> c & base[b] >> c & 1):
                continue
            rows = list(base)
            rows[a] ^= (1 << b) | (1 << c)
            rows[b] ^= (1 << a) | (1 << c)
            rows[c] ^= (1 << a) | (1 << b)
            triangle_on_active.add(canonical_graph(rows))
    union = triangle_on_isolates | triangle_on_active
    counts = len(triangle_on_isolates), len(triangle_on_active), len(union)
    if counts != (89, 3956, 3979):
        raise ArithmeticError(f'unexpected residual class counts {counts}')
    with args.output.open('w') as out:
        for graph in sorted(union):
            print(*graph, file=out)
    print(f'{len(union)} residual classes with three isolated points')


if __name__ == '__main__':
    main()
