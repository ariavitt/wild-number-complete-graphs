"""Distinguish the 80 Steiner triple systems by alternating cycle lengths."""
from itertools import combinations
from pathlib import Path


def signature(row):
    mates = [[v for _ in range(15)] for v in range(15)]
    covered = set()
    for token in row.split():
        a, b, c = (int(ch, 16) for ch in token)
        if not 0 <= a < b < c < 15:
            raise ValueError("invalid line")
        for x, y, z in ((a, b, c), (b, c, a), (a, c, b)):
            if (x, y) in covered:
                raise ValueError("repeated pair")
            covered.add((x, y))
            mates[x][y] = mates[y][x] = z
    if len(covered) != 105:
        raise ValueError("incomplete system")
    rows = [[] for _ in range(15)]
    for a, b in combinations(range(15), 2):
        rest = set(range(15)) - {a, b, mates[a][b]}
        lengths = []
        while rest:
            x = min(rest)
            length = 0
            while x in rest:
                y = mates[a][x]
                rest.remove(x)
                rest.remove(y)
                length += 2
                x = mates[b][y]
            lengths.append(length)
        for point in (a, b):
            rows[point].append(tuple(sorted(lengths)))
    return tuple(sorted(tuple(sorted(row)) for row in rows))


if __name__ == '__main__':
    systems = Path(__file__).with_name('steiner15-systems.txt').read_text().splitlines()
    if len(systems) != 80 or len(set(map(signature, systems))) != 80:
        raise ValueError("expected 80 distinct isomorphism invariants")
    print("80 valid Steiner triple systems with pairwise distinct signatures")
