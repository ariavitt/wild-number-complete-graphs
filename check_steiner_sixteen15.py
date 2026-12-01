"""Enumerate residual graphs at 16–18 singles and generate the larger leaves at 19 and 20."""
import argparse
from itertools import combinations
from pathlib import Path

from check_steiner_fourteen15 import add_cycle, cycle, leave_charts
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


def enumerate_residuals(leave, outputs, singles=16, seeds=None):
    n = 1 + max(b for a,b in leave)
    full_groups = []
    by_diagonal = {}
    for vertices in combinations(range(n), 3):
        t = triangle(*vertices)
        hits = t & leave
        if len(hits) == 3:
            full_groups.append([(t, hits)])
        elif len(hits) == 2:
            # Only one single can cover this outside pair.
            diagonal, = t - leave
            by_diagonal.setdefault(diagonal, []).append((t, hits))
    full_triangles = len(full_groups)
    groups = full_groups + list(by_diagonal.values())

    accepted = set()

    def zero(slots, outside, forbidden, fresh):
        edges = leave | outside
        if not slots:
            key = frozenset(outside)
            if key not in accepted and any(forbidden.isdisjoint(d) for d in decompositions(outside)):
                accepted.add(key)
                outputs.add(canonical(edges))
            return
        # A fresh point in the last single would force that single to be a double.
        limit = fresh if slots == 1 else min(15, fresh+3)
        # If a pair has no possible third point yet, at least one endpoint
        # must receive a new incident edge in the last outside triangle.
        unsupported = []
        if slots == 1:
            neighbors = [0]*fresh
            for a,b in outside:
                neighbors[a] |= 1 << b
                neighbors[b] |= 1 << a
            unsupported = [(a,b) for a,b in outside if not neighbors[a] & neighbors[b]]
        for v in combinations(range(limit), 3):
            if any(a not in v and b not in v for a,b in unsupported):
                continue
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
        remaining_full = max(0, full_triangles-i)
        if slots < 0 or needed > slots + len(groups)-i + remaining_full:
            return
        # Only the remaining full leave triangles can supply a third incidence.
        if needed > 2*slots + remaining_full:
            return
        if i == len(groups):
            remaining = [e for e in sorted(leave) for _ in range(demand[e])]
            if seeds is not None:
                # The remaining singles use one requested pair each, or none.
                # Dense labels preserve the order used to introduce fresh points.
                def masks(edges):
                    row = [0]*n
                    for a,b in edges:
                        row[a] |= 1 << b
                        row[b] |= 1 << a
                    return row
                print(n, slots-len(remaining), *masks(leave), *masks(outside),
                      *((1<<a) | (1<<b) for a,b in remaining), file=seeds)
                return
            one(remaining, 0, slots, outside, n, -1)
            return
        select(i+1, slots, outside)
        for t, hits in groups[i]:
            if not all(demand[e] for e in hits):
                continue
            for e in hits:
                demand[e] -= 1
            select(i+1, slots-1, outside | (t-leave))
            for e in hits:
                demand[e] += 1
    select(0, singles, set())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--six-cycles', type=Path, help='residual graphs from sixcycle16')
    boundary = parser.add_mutually_exclusive_group()
    boundary.add_argument('--singles', type=int, choices=(16, 17, 18), default=16)
    boundary.add_argument('--nineteen-large-leaves', dest='singles', action='store_const', const=19,
                          help='check only the 12- and 15-edge leaves at nineteen singles')
    boundary.add_argument('--twenty-large-leaves', dest='singles', action='store_const', const=20,
                          help='check only the 12- and 15-edge leaves at twenty singles')
    boundary.add_argument('--export-nine-edge-seeds', type=int, choices=(18, 19, 20), metavar='H',
                          help='write the nine-edge partial single families for the C++ search')
    args = parser.parse_args()
    singles = args.singles
    nine, twelve = leave_charts()
    if args.export_nine_edge_seeds:
        if args.six_cycles:
            parser.error('seed export takes no six-cycle input')
        charts = {canonical(g):g for g in nine if next(decompositions(g), None) is None}
        if len(charts) != 8:
            raise ArithmeticError('expected eight nine-edge charts')
        with args.output.open('w') as seeds:
            for g in charts.values():
                enumerate_residuals(g, set(), args.export_nine_edge_seeds, seeds)
        return
    if singles >= 19 and args.six_cycles:
        parser.error('the large-leave search covers only 12 and 15 leave edges')
    if singles >= 18:
        # Twelve-edge leaves may now be triangle-free. Their cycle lengths
        # partition twelve into parts of size at least four.
        twelve.add(cycle(tuple(range(12))))
        for a,b in ((8,4), (7,5), (6,6)):
            twelve.update(add_cycle(cycle(tuple(range(a))), b))
        for base in add_cycle(cycle(tuple(range(4))), 4):
            twelve.update(add_cycle(base, 4))
    leaves = {9: nine, 12: twelve}
    if singles >= 19:
        del leaves[9]
    if singles >= 17:
        # Removing a triangle from a nondecomposable fifteen-edge leave
        # leaves a nondecomposable twelve-edge chart.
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
    expected = {
        16: {9: (8,13), 12: (10,0)},
        17: {9: (8,132), 12: (46,1), 15: (1,0)},
        18: {9: (8,1467), 12: (95,9), 15: (9,0)},
        19: {12: (95,65), 15: (41,3)},
        20: {12: (95,1180), 15: (173,4)},
    }[singles]
    observed = {size: (len(checked[size]), len(outputs[size])) for size in leaves}
    if observed != expected:
        raise ArithmeticError(f"unexpected leave or residual class count: {observed}")
    if args.six_cycles:
        with args.six_cycles.open() as rows:
            outputs[6] = {canonical_graph(tuple(map(int,row.split()))) for row in rows}
        if len(outputs[6]) != {16:1566, 17:17572, 18:234455}[singles]:
            raise ArithmeticError("unexpected six-cycle residual count")
        checked[6] = {None}
    with args.output.open('w') as out:
        for m in sorted(outputs):
            print(f"{m} edges: {len(checked[m])} leave classes, {len(outputs[m])} residual classes")
            for graph in sorted(outputs[m]):
                print(*graph, file=out)


if __name__ == '__main__':
    main()
