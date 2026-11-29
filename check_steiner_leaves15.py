"""Check the exceptional six- and nine-edge leaves using prescribed single-triple counts."""
from collections import Counter
from itertools import combinations

from check_steiner_hexagon15 import triangle, decompositions


CYCLE = {tuple(sorted((i, (i+1) % 6))) for i in range(6)}


def completion_distances(leave, single_count=13, redraws=None):
    first_new = 1 + max(b for a, b in leave)
    heavy = [triangle(*t) for t in combinations(range(first_new), 3)
             if len(triangle(*t) & leave) >= 2]
    distances = Counter()

    def complete(singles, outside):
        for doubles in decompositions(outside):
            if set(doubles).intersection(singles):
                continue
            residual = leave | outside
            if len(singles) != single_count or len(doubles) != single_count - len(leave):
                raise ArithmeticError("inconsistent multiplicities")
            weights = dict.fromkeys(singles, 1)
            weights.update(dict.fromkeys(doubles, 2))
            best = max((sum(weights.get(t, 0) for t in lines)
                        for lines in decompositions(residual)), default=-1)
            if best < 0:
                raise ArithmeticError("residual graph has no Steiner completion")
            distance = len(residual) - best
            distances[distance] += 1
            if redraws is not None and distance > 14:
                # Use a deterministic completion for the embedding check.
                lines = min(tuple(sorted(tuple(sorted({v for e in t for v in e}))
                                         for t in cover))
                            for cover in decompositions(residual))
                redraws.add(lines)

    def one_edge(remaining, singles, outside, next_vertex):
        if not remaining:
            def add_zero(lines, pairs, first_unused):
                if len(lines) == single_count:
                    complete(lines, pairs)
                    return
                for vertices in combinations(range(min(15, first_unused + 3)), 3):
                    new = tuple(v for v in vertices if v >= first_unused)
                    if new != tuple(range(first_unused, first_unused + len(new))):
                        continue
                    t = triangle(*vertices)
                    if t.isdisjoint(leave | pairs):
                        add_zero(lines + [t], pairs | t, first_unused + len(new))
            add_zero(singles, outside, next_vertex)
            return
        a, b = remaining[0]
        for c in range(min(15, next_vertex + 1)):
            if c in (a, b):
                continue
            t = triangle(a, b, c)
            if len(t & leave) == 1 and t.isdisjoint(outside):
                one_edge(remaining[1:], singles + [t], outside | (t-leave),
                         max(next_vertex, c+1))

    def choose_heavy(i, singles, outside, demand):
        slots = single_count - len(singles)
        # A remaining triple ordinarily supplies one incidence. Count the
        # largest possible extra contribution from all unprocessed heavy triples.
        bonus = sum(len(t & leave) - 1 for t in heavy[i:])
        if sum(demand.values()) > slots + bonus:
            return
        if i == len(heavy):
            one_edge(sorted(demand.elements()), singles, outside, first_new)
            return
        t = heavy[i]
        choose_heavy(i+1, singles, outside, demand)
        if t.isdisjoint(outside) and all(demand[e] > 0 for e in t & leave):
            choose_heavy(i+1, singles + [t], outside | (t-leave), demand - Counter(t & leave))

    choose_heavy(0, [], set(), Counter({e: 3 for e in leave}))
    return distances


def main():
    counts = completion_distances(CYCLE)
    if counts != {12: 8, 14: 6}:
        raise ArithmeticError(f"unexpected six-cycle results {counts}")
    charts = 0
    for overlap in range(4):
        fresh = tuple(range(6, 9-overlap))
        for old in combinations(range(6), overlap):
            t = triangle(*(old + fresh))
            leave = CYCLE | t
            if t & CYCLE or next(decompositions(leave), None) is not None:
                continue
            charts += 1
            if completion_distances(leave):
                raise ArithmeticError("surviving nine-edge template")
    if charts != 16:
        raise ArithmeticError(f"unexpected number of nine-edge charts {charts}")
    print("Six-cycle distances: 8 templates at 12 and 6 at 14; "
          "no templates on 16 nondecomposable nine-edge charts")


if __name__ == '__main__':
    main()
