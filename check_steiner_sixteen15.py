"""Enumerate residual graphs for nine- and twelve-edge leaves at h=16."""
import argparse
from itertools import combinations
from pathlib import Path

from check_steiner_fourteen15 import leave_charts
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


def enumerate_residuals(leave, outputs):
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
    select(0, 16, set())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--six-cycles', type=Path, help='labeled residual graphs from sixcycle16')
    args = parser.parse_args()
    checked = {9:set(), 12:set()}
    outputs = {9:set(), 12:set()}
    nine, twelve = leave_charts()
    for g in nine | twelve:
        m = len(g)
        if m == 12:
            vertices = {x for e in g for x in e}
            if sum(triangle(*t) <= g for t in combinations(vertices,3)) < 4:
                continue
        if next(decompositions(g), None) is not None:
            continue
        key = canonical(g)
        if key in checked[m]:
            continue
        checked[m].add(key)
        enumerate_residuals(g, outputs[m])
    if (len(checked[9]), len(checked[12]), len(outputs[9]), len(outputs[12])) != (8, 10, 13, 0):
        raise ArithmeticError("unexpected nine- or twelve-edge enumeration")
    if args.six_cycles:
        with args.six_cycles.open() as rows:
            outputs[6] = {canonical_graph(tuple(map(int,row.split()))) for row in rows}
        if len(outputs[6]) != 1566:
            raise ArithmeticError("unexpected six-cycle residual count")
        checked[6] = {None}
    with args.output.open('w') as out:
        for m in sorted(outputs):
            print(f"{m} edges: {len(checked[m])} leave classes, {len(outputs[m])} residual classes")
            for graph in sorted(outputs[m]):
                print(*graph, file=out)


if __name__ == '__main__':
    main()
