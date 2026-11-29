"""Complete the six-cycle leave when exactly twelve triples are singly closed."""
from itertools import combinations


def triangle(a, b, c):
    return frozenset(combinations(sorted((a, b, c)), 2))


def decompositions(edges):
    """Branch over the triangle covering the least uncovered pair."""
    if not edges:
        yield ()
        return
    a, b = min(edges)
    for x, y in edges:
        if x != a or y == b:
            continue
        line = triangle(a, b, y)
        if line <= edges:
            for rest in decompositions(edges - line):
                yield (line,) + rest


def check_hexagon():
    cycle = tuple(tuple(sorted((i, (i+1) % 6))) for i in range(6))
    leave = set(cycle)
    wedges = tuple(triangle((i-1) % 6, i, (i+1) % 6) for i in range(6))
    diagonals = set.union(set(), *(line - leave for line in wedges))

    def extensions(i, outside_pairs, next_vertex, singles):
        if i == 6:
            for doubles in decompositions(outside_pairs):
                residual = leave | outside_pairs
                if len(doubles) != 6 or len(residual) != 24:
                    raise ValueError("inconsistent residual size")
                weight = dict.fromkeys(wedges + singles, 1)
                weight.update(dict.fromkeys(doubles, 2))
                # Each closure of a selected line preserves one edge color.
                best = max((sum(weight.get(line, 0) for line in covering)
                            for covering in decompositions(residual)), default=0)
                if len(residual) - best > 12:
                    raise ValueError("no completion within twelve edge changes")
                yield best
            return
        a, b = cycle[i]
        # A new vertex receives its name in order of first occurrence.
        for c in range(next_vertex + 1):
            if c in (a, b):
                continue
            line = triangle(a, b, c)
            if len(line & leave) == 1 and line.isdisjoint(outside_pairs):
                yield from extensions(i+1, outside_pairs | (line-leave),
                                      max(next_vertex, c+1), singles + (line,))

    scores = list(extensions(0, diagonals, 6, ()))
    if sorted(scores) != [12]*4:
        raise ValueError(f"unexpected completion scores {scores}")
    print("Six-cycle leave: four labeled templates, twelve changes suffice for each")


if __name__ == '__main__':
    check_hexagon()
