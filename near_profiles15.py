"""Rooted multigraph profiles of a five-triple partition and one disconnected color."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import factorial, prod

CELLS = tuple(combinations_with_replacement(range(5), 2))
PERMUTED = [tuple(CELLS.index(tuple(sorted((p[i], p[j])))) for i, j in CELLS)
            for tail in permutations(range(1, 5)) for p in [(0,) + tail]]


def profiles():
    # Block zero contains the vertex omitted by the color.
    degrees = [2, 3, 3, 3, 3]
    counts = [0] * len(CELLS)
    orbits = Counter()

    def visit(k):
        if k == len(CELLS):
            if any(degrees):
                return
            reached = {0}
            for _ in range(4):
                for (i, j), n in zip(CELLS, counts):
                    if n and (i in reached or j in reached):
                        reached.update((i, j))
            if len(reached) == 5:
                return
            key = min(tuple(counts[i] for i in perm) for perm in PERMUTED)
            # Number of partitions with this ordered adjacency matrix, summed
            # below by first counting matchings for a fixed labeled partition.
            divisor = prod(factorial(n) * (2**n if i == j else 1)
                           for (i, j), n in zip(CELLS, counts))
            orbits[key] += factorial(2) * factorial(3)**4 // divisor
            return
        i, j = CELLS[k]
        limit = degrees[i] // 2 if i == j else min(degrees[i], degrees[j])
        for n in range(limit + 1):
            counts[k] = n
            degrees[i] -= n
            degrees[j] -= n
            visit(k + 1)
            degrees[i] += n
            degrees[j] += n

    visit(0)
    # For a fixed omitted vertex there are 13!! matchings and N partitions.
    if sum(orbits.values()) * 1401400 != 191800 * 135135:
        raise ArithmeticError("profile count disagrees with enumeration of partitions")
    if any(n * 1401400 % 135135 for n in orbits.values()):
        raise ArithmeticError("nonintegral profile size")
    return {k: orbits[k] * 1401400 // 135135 for k in sorted(orbits)}


def representative(profile):
    # Assign the canonical matching (1,2), (3,4), ... to the seven graph edges.
    blocks = [1, 0, 0, 0, 0]
    v = 1
    for (i, j), n in zip(CELLS, profile):
        for _ in range(n):
            blocks[i] |= 1 << v
            blocks[j] |= 1 << (v + 1)
            v += 2
    if v != 15 or any(bin(mask).count('1') != 3 for mask in blocks):
        raise ArithmeticError("invalid profile")
    return blocks


if __name__ == '__main__':
    table = profiles()
    print('Disconnected rooted profiles:', len(table))
    for index, profile in enumerate(table):
        print(index, table[profile], representative(profile))
