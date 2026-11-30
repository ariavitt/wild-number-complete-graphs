"""Generate the possible residual graphs with 20 singles and an 18-edge leave."""
import argparse
from itertools import combinations, combinations_with_replacement
from pathlib import Path

from check_steiner_sixcycle15 import canonical_graph


def group_sizes(n, largest=5):
    if n == 0:
        yield ()
    for size in range(1, min(n, largest) + 1):
        for tail in group_sizes(n-size, size):
            yield (size,) + tail


def enumerate_graphs(n, target, groups, outputs):
    # The core contains the high-degree vertices and at most one exceptional
    # degree-four vertex. Each remaining group belongs to a five-clique.
    core = range(len(target))
    adj = [0]*n

    def finish(a):
        if a == len(core):
            outputs.add(canonical_graph(adj))
            return
        need = target[a] - bin(adj[a]).count('1')
        available = [b for b in range(a+1, len(core)) if not (adj[a] >> b) & 1
                     and bin(adj[b]).count('1') < target[b]]
        if not 0 <= need <= len(available):
            return
        for neighbors in combinations(available, need):
            for b in neighbors:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
            finish(a+1)
            for b in neighbors:
                adj[a] ^= 1 << b
                adj[b] ^= 1 << a

    def add_group(i, start):
        if i == len(groups):
            finish(0)
            return
        size = groups[i]
        group = tuple(range(start, start+size))
        for neighbors in combinations(core, 5-size):
            clique = neighbors + group
            points = sum(1 << v for v in clique)
            previous = adj[:]
            for v in clique:
                adj[v] |= points ^ (1 << v)
            if all(bin(adj[v]).count('1') <= target[v] for v in neighbors):
                add_group(i+1, start+size)
            adj[:] = previous

    add_group(0, len(core))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    outputs = set()
    for n in (8, 9, 10):
        for high in range(4, n+1):
            for degrees in combinations_with_replacement(range(6, n, 2), high):
                if sum(degrees) + 4*(n-high) != 48:
                    continue
                for exceptional in range(min(1, n-high)+1):
                    target = degrees + (4,)*exceptional
                    for groups in group_sizes(n-len(target)):
                        enumerate_graphs(n, target, groups, outputs)
    if sorted(map(len, outputs)) != [8, 9, 9, 10]:
        raise ArithmeticError('unexpected residual graph classes')
    with args.output.open('w') as out:
        for graph in sorted(outputs):
            print(*graph, file=out)


if __name__ == '__main__':
    main()
