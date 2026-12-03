"""Enumerate core-to-outside incidence masks for thirteen support points."""
import argparse
from itertools import combinations, permutations
from pathlib import Path


def incidences(core, missing_pair):
    size = len(core)
    outside = 14 - size
    missing = [13 - degree - (i in missing_pair) for i, degree in enumerate(core)]
    rows = {(0,) * outside}
    for i, count in enumerate(missing):
        rows = {
            tuple(sorted(mask | (1 << i) if j in selected else mask
                         for j, mask in enumerate(row)))
            for row in rows for selected in combinations(range(outside), count)
        }
    maps = []
    for perm in permutations(range(size)):
        if any(core[i] != core[perm[i]] for i in range(size)):
            continue
        if {perm[i] for i in missing_pair} != set(missing_pair):
            continue
        maps.append([sum(1 << perm[i] for i in range(size) if mask & (1 << i))
                     for mask in range(1 << size)])
    return sorted({min(tuple(sorted(table[mask] for mask in row)) for table in maps)
                   for row in rows})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--core', choices=('four', 'three', 'three-01', 'three-12'), default='four')
    args = parser.parse_args()
    pair = {'three-01': (0, 1), 'three-12': (1, 2)}.get(args.core, ())
    core = [12] + [10] * (4 if args.core == 'four' else 3)
    with args.output.open('w') as out:
        for row in incidences(core, pair):
            print(*row, file=out)


if __name__ == '__main__':
    main()
