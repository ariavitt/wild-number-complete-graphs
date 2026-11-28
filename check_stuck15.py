"""Check seven failures of one-swap repair by direct graph connectivity."""
from itertools import combinations
import json

from construct15 import validate
from near_profiles15 import profiles, representative
from joint_moment15 import REMOVED
from third_moment15 import ROOT


def exchange(blocks, u, v):
    if not (0 <= u < 15 and 0 <= v < 15):
        raise ValueError('vertex outside K15')
    i, = (i for i,b in enumerate(blocks) if b & (1 << u))
    j, = (j for j,b in enumerate(blocks) if b & (1 << v))
    if i == j:
        raise ValueError('exchange must use two distinct blocks')
    result = list(blocks)
    change = (1 << u) | (1 << v)
    result[i] ^= change
    result[j] ^= change
    return result


def neighbors(blocks):
    for u, v in combinations(range(15), 2):
        if any(b & (1 << u) and b & (1 << v) for b in blocks):
            continue
        yield (u, v), exchange(blocks, u, v)


def failures(colors, blocks):
    trees = [[] for _ in range(15)]
    for mask in blocks:
        a,b,c = (v for v in range(15) if mask & (1 << v))
        for u,v in ((a,b), (a,c)):
            trees[u].append(v)
            trees[v].append(u)
    bad = []
    for i, matching in enumerate(colors):
        graph = [row.copy() for row in trees]
        for u,v in matching:
            graph[u].append(v)
            graph[v].append(u)
        seen = {0}
        stack = [0]
        while stack:
            for v in graph[stack.pop()]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != 15:
            bad.append(i)
    return bad


def main():
    archive = json.loads((ROOT / 'one-swap-obstructions.json').read_text())
    if {row['profile'] for row in archive} != set(range(14)) - REMOVED or len(archive) != 7:
        raise ArithmeticError('incomplete profile coverage')
    for row in archive:
        colors = row['colors']
        validate(colors)
        if colors[0] != [[i, i+1] for i in range(1, 15, 2)]:
            raise ArithmeticError('unexpected marked matching')
        blocks = representative(list(profiles())[row['profile']])
        if failures(colors, blocks) != [0]:
            raise ArithmeticError('incorrect initial failures')
        adjacent = list(neighbors(blocks))
        if len(adjacent) != 90 or any(not failures(colors, b) for _,b in adjacent):
            raise ArithmeticError('one-swap repair exists')
        if len(row['repair']) != 2:
            raise ArithmeticError('expected two exchanges')
        for u,v in row['repair']:
            blocks = exchange(blocks, u, v)
        if failures(colors, blocks):
            raise ArithmeticError('two-swap witness failed')
    print('All seven initial profiles require exactly two swaps in their archived examples.')


if __name__ == '__main__':
    main()
