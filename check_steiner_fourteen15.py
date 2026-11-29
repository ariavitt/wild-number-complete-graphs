"""Generate the local Steiner redraws needed at fourteen singly closed triples."""
import argparse
from itertools import combinations, permutations
from pathlib import Path

from check_steiner_leaves15 import CYCLE, completion_distances, decompositions, triangle


def cycle(order):
    return frozenset(tuple(sorted(pair)) for pair in zip(order, order[1:] + order[:1]))


def add_cycle(graph, size):
    """Identify any subset of the new cycle vertices with distinct old vertices."""
    n = 1 + max(b for a, b in graph)
    for shared in range(min(n, size) + 1):
        for old in combinations(range(n), shared):
            vertices = old + tuple(range(n, n + size - shared))
            for rest in permutations(vertices[1:]):
                if rest[0] > rest[-1]:
                    continue
                extra = cycle((vertices[0],) + rest)
                if graph.isdisjoint(extra):
                    yield graph | extra


def leave_charts():
    # A decomposable nine-edge graph followed by a triangle is already covered.
    nine = {cycle(tuple(range(9)))}
    nine.update(add_cycle(cycle(tuple(range(5))), 4))
    nine.update(add_cycle(frozenset(CYCLE), 3))
    twelve = {g for base in nine for g in add_cycle(base, 3)}
    return nine, twelve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    nine, twelve = leave_charts()
    for g in twelve:
        vertices = {v for e in g for v in e}
        triangles = sum(triangle(*t) <= g for t in combinations(vertices, 3))
        if triangles >= 8 and next(decompositions(g), None) is None:
            raise ArithmeticError("uncovered twelve-edge leave")
    redraws = set()
    for g in nine:
        if next(decompositions(g), None) is None and completion_distances(g, 14):
            raise ArithmeticError("surviving nine-edge configuration")
    counts = completion_distances(CYCLE, 14, redraws)
    if counts != {13: 66, 14: 714, 15: 204, 16: 138, 18: 84}:
        raise ArithmeticError(f"unexpected completion distances {counts}")
    if (len(nine), len(twelve), len(redraws)) != (60, 1835, 127):
        raise ArithmeticError("unexpected chart or redraw count")
    with args.output.open('w') as f:
        for template in sorted(redraws):
            print(' '.join(''.join(format(v, 'x') for v in t) for t in template), file=f)
    print(f"{len(nine)} nine-edge charts, {len(twelve)} twelve-edge charts, "
          f"{sum(counts.values())} six-cycle templates, {len(redraws)} redraw patterns")


if __name__ == '__main__':
    main()
