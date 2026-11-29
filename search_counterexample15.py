"""Refine a SAT instance whose solutions may refute the ten-edge bound on K15."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import random

from first_triple import partitions
from nine_points import closed_sets
from near_profiles15 import profiles, representative
from construct15 import validate


class Encoding:
    def __init__(self, solver):
        self.solver = solver
        self.variables = 0
        self.edges = {}
        self.cuts = {}
        self.clauses = []
        vertices = range(15)
        for u, v in combinations(vertices, 2):
            literals = []
            for c in vertices:
                if c not in (u, v):
                    self.edges[u, v, c] = self.fresh()
                    literals.append(self.edges[u, v, c])
            self.add(literals)
        for c in vertices:
            for u in vertices:
                if u == c:
                    continue
                incident = [self.edge(u, v, c) for v in vertices if v not in (u, c)]
                for a, b in combinations(incident, 2):
                    self.add([-a, -b])
        # Relabel simultaneously the vertices and their omitted colors.
        for v in range(1, 15, 2):
            self.add([self.edge(v, v + 1, 0)])

    def fresh(self):
        self.variables += 1
        return self.variables

    def edge(self, u, v, c):
        return self.edges[min(u, v), max(u, v), c]

    def add(self, clause):
        self.clauses.append(clause)
        self.solver.add_clause(clause)

    def closed_cut(self, mask):
        if mask in self.cuts:
            return self.cuts[mask]
        cut = self.fresh()
        self.cuts[mask] = cut
        points = [v for v in range(15) if mask >> v & 1]
        reasons = []
        for c in range(15):
            if (c in points) != (len(points) % 2 == 1):
                continue
            reason = self.fresh()
            reasons.append(reason)
            for u in points:
                if u != c:
                    self.add([-reason] + [self.edge(u, v, c) for v in points if v not in (u, c)])
        self.add([-cut] + reasons)
        return cut

    def block_partition(self, blocks):
        self.add([self.closed_cut(s) for s in cuts(blocks)])

    def require_unique_failure(self, blocks):
        # Color zero already fails by construction of the rooted profile.
        for mask in cuts(blocks):
            for c in range(1, 15):
                crossing = [lit for (u, v, color), lit in self.edges.items()
                            if color == c and ((mask >> u) ^ (mask >> v)) & 1]
                self.add(crossing)

    def block_swaps(self, blocks, radius=1):
        original = set(cuts(blocks))
        color_zero = closed_sets([(i, i + 1) for i in range(1, 15, 2)])
        removed = original - color_zero
        signatures = set()
        for adjacent in swap_ball(blocks, radius):
            new_cuts = set(cuts(adjacent))
            if color_zero.isdisjoint(new_cuts):
                # Every original cut that color zero crosses is open for all colors.
                signatures.add(tuple(sorted(new_cuts - removed)))
        for signature in sorted(signatures):
            self.add([self.closed_cut(s) for s in signature])
        return len(signatures)

    def coloring(self, model):
        selected = set(lit for lit in model if lit > 0)
        colors = [[] for _ in range(15)]
        for (u, v, c), literal in self.edges.items():
            if literal in selected:
                colors[c].append((u, v))
        validate(colors)
        return colors


def cuts(blocks):
    return list(blocks) + [a | b for a, b in combinations(blocks, 2)]


def swap_ball(blocks, radius):
    start = tuple(sorted(blocks))
    seen = {start}
    frontier = {start}
    for _ in range(radius):
        next_frontier = set()
        for current in sorted(frontier):
            for i, j in combinations(range(5), 2):
                left = [v for v in range(15) if current[i] & (1 << v)]
                right = [v for v in range(15) if current[j] & (1 << v)]
                for u in left:
                    for v in right:
                        adjacent = list(current)
                        change = (1 << u) | (1 << v)
                        adjacent[i] ^= change
                        adjacent[j] ^= change
                        next_frontier.add(tuple(sorted(adjacent)))
        frontier = next_frontier - seen
        seen.update(frontier)
        yield from sorted(frontier)


def witnesses(colors, rng, batch):
    closed = set().union(*(closed_sets(m) for m in colors))
    points = list(range(15))
    seen = set()
    for _ in range(12 * batch):
        rng.shuffle(points)
        blocks = tuple(sorted(sum(1 << v for v in points[i:i+3]) for i in range(0, 15, 3)))
        if blocks not in seen and closed.isdisjoint(cuts(blocks)):
            seen.add(blocks)
            if len(seen) == batch:
                break
    if seen:
        return sorted(seen)
    # A negative decision requires exhausting every partition.
    return next(([b] for b in partitions(tuple(range(15))) if closed.isdisjoint(cuts(b))), [])


def main():
    from pysat.solvers import Minisat22
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--conflicts', type=int, default=100000, help='per SAT call')
    parser.add_argument('--profile', type=int, choices=range(14), help='restrict to one rooted near-witness type')
    parser.add_argument('--swap-radius', type=int, choices=(1, 2), default=1,
                        help='constrain layouts reachable within this many exchanges')
    parser.add_argument('--batch', type=int, default=64)
    parser.add_argument('--cnf', type=Path, help='save final relaxation for an external proof-producing solver')
    args = parser.parse_args()
    if min(args.conflicts, args.batch) < 1:
        parser.error('positive budgets required')
    rng = random.Random(15)
    with Minisat22() as solver:
        enc = Encoding(solver)
        if args.profile is not None:
            profile = list(profiles())[args.profile]
            blocks = representative(profile)
            enc.require_unique_failure(blocks)
            print('Distinct swap constraints:', enc.block_swaps(blocks, args.swap_radius), flush=True)
        models = 0
        blocked = 0
        while True:
            solver.conf_budget(args.conflicts)
            status = solver.solve_limited()
            if status is None:
                print('UNKNOWN: conflict limit reached')
                break
            if status is False:
                print('UNSAT reported; independent proof replay required')
                break
            colors = enc.coloring(solver.get_model())
            solutions = witnesses(colors, rng, args.batch)
            if not solutions:
                print('Candidate with no five-triple witness:', json.dumps(colors))
                break
            for blocks in solutions:
                enc.block_partition(blocks)
            models += 1
            blocked += len(solutions)
            print(f'{models} models rejected; {blocked} witness partitions constrained', flush=True)
        if args.cnf:
            with args.cnf.open('w') as out:
                print('p cnf', enc.variables, len(enc.clauses), file=out)
                for clause in enc.clauses:
                    print(*clause, 0, file=out)


if __name__ == '__main__':
    main()
