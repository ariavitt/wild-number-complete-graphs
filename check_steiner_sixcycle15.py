"""Generate all 33-edge residual graphs for a six-cycle and fifteen single triples."""
import argparse
from itertools import combinations
from pathlib import Path

from check_steiner_hexagon15 import decompositions


def canonical_graph(adj):
    """Refine vertex classes, then try all distinct choices at each unresolved class."""
    def refine(groups):
        while True:
            refined = []
            masks = [sum(1 << v for v in group) for group in groups]
            for group in groups:
                buckets = {}
                for v in group:
                    signature = tuple(bin(adj[v] & mask).count('1') for mask in masks)
                    buckets.setdefault(signature, []).append(v)
                refined.extend(tuple(buckets[k]) for k in sorted(buckets))
            if len(refined) == len(groups):
                break
            groups = refined
        unresolved = [(len(group), i) for i, group in enumerate(groups) if len(group) > 1]
        if not unresolved:
            order = [group[0] for group in groups]
            return tuple(sum(1 << j for j, u in enumerate(order) if adj[v] >> u & 1)
                         for v in order)
        _, i = min(unresolved)
        children = []
        for j, v in enumerate(groups[i]):
            # Swapping twins preserves the graph and all current classes.
            if any(not ((adj[v] ^ adj[u]) & ~((1 << v) | (1 << u))) for u in groups[i][:j]):
                continue
            rest = tuple(u for u in groups[i] if u != v)
            children.append(refine(groups[:i] + [(v,), rest] + groups[i+1:]))
        return min(children)

    return refine([tuple(range(len(adj)))])


def generate(wedges, accepted):
    # The adjacency masks track only the outside pairs of the single triples.
    adj = [0]*15
    demand = [3]*6

    def toggle(a, b):
        adj[a] ^= 1 << b
        adj[b] ^= 1 << a

    for center in wedges:
        toggle((center-1) % 6, (center+1) % 6)
        demand[(center-1) % 6] -= 1
        demand[center] -= 1
    remaining = [edge for edge, count in enumerate(demand) for _ in range(count)]

    def zero_edge(left, n, forbidden):
        uncovered = [(u, v) for u in range(n) for v in range(u+1, n)
                     if adj[u] >> v & 1 and not adj[u] & adj[v]]
        if not left:
            key = tuple(adj[:n])
            if uncovered or key in accepted:
                return
            edges = {(u, v) for u in range(n) for v in range(u+1, n) if adj[u] >> v & 1}
            if any(forbidden.isdisjoint(cover) for cover in decompositions(edges)):
                accepted.add(key)
            return
        # A new vertex of the last triple would have only two neighbors,
        # forcing that same single triple to be used as a double.
        limit = n if left == 1 else min(15, n+3)
        for a, b, c in combinations(range(limit), 3):
            points = (a, b, c)
            fresh = tuple(v for v in points if v >= n)
            if fresh != tuple(range(n, n+len(fresh))):
                continue
            if left == 1 and any(u not in points and v not in points for u, v in uncovered):
                continue
            pairs = ((a, b), (a, c), (b, c))
            if any(adj[u] >> v & 1 or (v < 6 and v-u in (1, 5)) for u, v in pairs):
                continue
            for u, v in pairs:
                toggle(u, v)
            zero_edge(left-1, max(n, c+1), forbidden | {frozenset(pairs)})
            for u, v in pairs:
                toggle(u, v)

    def one_edge(j, n, previous):
        if j == len(remaining):
            zero_edge(len(wedges)-3, n, set())
            return
        a = remaining[j]
        b = (a+1) % 6
        start = previous+1 if j and a == remaining[j-1] else 0
        for v in range(start, min(n+1, 15)):
            if v in (a, b, (a-1) % 6, (b+1) % 6) or (adj[a] | adj[b]) >> v & 1:
                continue
            toggle(a, v)
            toggle(b, v)
            one_edge(j+1, max(n, v+1), v)
            toggle(a, v)
            toggle(b, v)

    one_edge(0, 6, -1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    graphs = set()
    for count in range(3, 7):
        accepted = set()
        for centers in combinations(range(6), count):
            orbit_min = min(tuple(sorted((i+s*v) % 6 for v in centers))
                            for i in range(6) for s in (-1, 1))
            if centers == orbit_min:
                generate(centers, accepted)
        classes = set()
        for outside in accepted:
            adj = list(outside)
            for a in range(6):
                b = (a+1) % 6
                adj[a] |= 1 << b
                adj[b] |= 1 << a
            classes.add(canonical_graph(adj))
        graphs.update(classes)
        print(f"{count} wedges: {len(accepted)} labeled outputs, {len(classes)} classes", flush=True)
    if len(graphs) != 122:
        raise ArithmeticError(f"unexpected class count {len(graphs)}")
    with args.output.open('w') as out:
        for graph in sorted(graphs):
            print(*graph, file=out)


if __name__ == '__main__':
    main()
