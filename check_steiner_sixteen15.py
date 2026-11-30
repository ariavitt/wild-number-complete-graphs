"""Enumerate residual graphs at sixteen or seventeen singly closed triples."""
import argparse
from itertools import combinations
from pathlib import Path

from check_steiner_fourteen15 import add_cycle, leave_charts
from check_steiner_hexagon15 import triangle, decompositions
from check_steiner_sixcycle15 import canonical_graph


def canonical(edges):
    vertices = sorted({v for e in edges for v in e})
    index = {v: i for i, v in enumerate(vertices)}
    adj = [0]*len(vertices)
    for a, b in edges:
        adj[index[a]] |= 1 << index[b]
        adj[index[b]] |= 1 << index[a]
    return canonical_graph(adj)


def enumerate_residuals(leave, outputs, singles=16):
    n = 1 + max(b for a,b in leave)
    heavy = []
    for vertices in combinations(range(n), 3):
        t = triangle(*vertices)
        hits = t & leave
        if len(hits) >= 2:
            heavy.append((t, hits))
    heavy.sort(key=lambda pair: -len(pair[1]))
    bonus = [0]*(len(heavy)+1)
    for i in reversed(range(len(heavy))):
        bonus[i] = bonus[i+1] + len(heavy[i][1])-1

    def zero(slots, outside, forbidden, fresh):
        edges = set().union(leave, outside)
        if not slots:
            if any(forbidden.isdisjoint(d) for d in decompositions(outside)):
                outputs.add(canonical(edges))
            return
        # A fresh point in the last single would force that single to be a double.
        limit = fresh if slots == 1 else min(15, fresh+3)
        for v in combinations(range(limit), 3):
            new = tuple(x for x in v if x >= fresh)
            if new != tuple(range(fresh, fresh+len(new))):
                continue
            t = triangle(*v)
            if t.isdisjoint(edges):
                zero(slots-1, outside | t, forbidden | {t}, fresh+len(new))

    def one(remaining, i, slots, outside, fresh, previous):
        if i == len(remaining):
            zero(slots, outside, set(), fresh)
            return
        a,b = remaining[i]
        start = previous+1 if i and remaining[i-1] == (a,b) else 0
        for c in range(start, min(15, fresh+1)):
            if c in (a,b):
                continue
            t = triangle(a,b,c)
            if len(t & leave) == 1 and t.isdisjoint(outside):
                one(remaining, i+1, slots-1, outside | (t-leave), max(fresh,c+1), c)

    demand = {e:3 for e in leave}
    def select(i, slots, outside):
        needed = sum(demand.values())
        if slots < 0 or needed > slots + bonus[i]:
            return
        if i == len(heavy):
            remaining = [e for e in sorted(leave) for _ in range(demand[e])]
            one(remaining, 0, slots, outside, n, -1)
            return
        t, hits = heavy[i]
        select(i+1, slots, outside)
        if t.isdisjoint(outside) and all(demand[e] for e in hits):
            for e in hits:
                demand[e] -= 1
            select(i+1, slots-1, outside | (t-leave))
            for e in hits:
                demand[e] += 1
    select(0, singles, set())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--six-cycles', type=Path, help='labeled residual graphs from sixcycle16')
    parser.add_argument('--singles', type=int, choices=(16, 17), default=16)
    args = parser.parse_args()
    singles = args.singles
    nine, twelve = leave_charts()
    leaves = {9: nine, 12: twelve}
    if singles == 17:
        # A possible nondecomposable fifteen-edge leave contains two
        # edge-disjoint triangles. Its twelve-edge remainder is one of these.
        bases = {}
        for graph in twelve:
            if next(decompositions(graph), None) is None:
                bases[canonical(graph)] = graph
        leaves[15] = {g for base in bases.values() for g in add_cycle(base, 3)}
    outputs = {}
    checked = {}
    for size, charts in leaves.items():
        outputs[size] = set()
        checked[size] = set()
        for g in charts:
            required = 3*size - 2*singles
            if required > 0:
                points = {v for edge in g for v in edge}
                if sum(triangle(*t) <= g for t in combinations(points,3)) < required:
                    continue
            if next(decompositions(g), None) is not None:
                continue
            key = canonical(g)
            if key in checked[size]:
                continue
            checked[size].add(key)
            enumerate_residuals(g, outputs[size], singles)
    expected = {9: (8,13), 12: (10,0)} if singles == 16 else {9: (8,132), 12: (46,1), 15: (1,0)}
    if {size: (len(checked[size]),len(outputs[size])) for size in leaves} != expected:
        raise ArithmeticError("unexpected leave or residual class count")
    if args.six_cycles:
        with args.six_cycles.open() as rows:
            outputs[6] = {canonical_graph(tuple(map(int,row.split()))) for row in rows}
        if len(outputs[6]) != (1566 if singles == 16 else 17572):
            raise ArithmeticError("unexpected six-cycle residual count")
        checked[6] = {None}
    with args.output.open('w') as out:
        for m in sorted(outputs):
            print(f"{m} edges: {len(checked[m])} leave classes, {len(outputs[m])} residual classes")
            for graph in sorted(outputs[m]):
                print(*graph, file=out)


if __name__ == '__main__':
    main()
