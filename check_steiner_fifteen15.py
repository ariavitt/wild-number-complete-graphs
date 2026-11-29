"""Reduce the fifteen-single case to a six-cycle and check an obstruction to completion."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from check_steiner_fourteen15 import leave_charts
from check_steiner_leaves15 import CYCLE, completion_distances, decompositions, triangle
from check_recolor15 import completions, connected
from construct15 import validate
from k15 import verify_blocks


def check_example():
    row = json.loads(Path(__file__).with_name('steiner-six-cycle15-example.json').read_text())
    colors = row['colors']
    if validate(colors) != 15:
        raise ValueError("expected K15")
    counts = Counter()
    for c, matching in enumerate(colors):
        for a, b in matching:
            if c in (a, b):
                raise ValueError("color label must be its missing vertex")
            counts[triangle(a, b, c)] += 1
    if Counter(counts.values()) != {1: 15, 2: 9, 3: 24}:
        raise ValueError("wrong multiplicities")
    all_pairs = set(combinations(range(15), 2))
    residual = all_pairs.difference(*(t for t in counts if counts[t] == 3))
    leave = residual.difference(*(t for t in counts if counts[t] == 2))
    if leave != CYCLE or next(decompositions(residual), None) is not None:
        raise ValueError("example must obstruct completion with the outside lines fixed")
    blocks = row['blocks']
    verify_blocks(colors, blocks)
    block_of = {v: i for i, block in enumerate(blocks) for v in block}
    neighbors = [[w for w in range(15) if tuple(sorted((v, w))) in residual]
                 for v in range(15)]
    checked = 0
    for c, matching in enumerate(colors):
        fixed = [(a, b) for a, b in matching if tuple(sorted((a, b))) not in residual]
        free = set(range(15)) - {c} - {v for edge in fixed for v in edge}
        for rest in completions(neighbors, sum(1 << v for v in free)):
            if not connected(fixed + list(rest), block_of):
                raise ValueError("disconnected residual redraw")
            checked += 1
    if checked != 58:
        raise ValueError("unexpected number of candidate color matchings")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    check_example()
    nine, twelve = leave_charts()
    patterns = set()
    totals = Counter()
    checked_nine = checked_twelve = 0
    for g in nine:
        if next(decompositions(g), None) is None:
            checked_nine += 1
            totals.update(completion_distances(g, 15, patterns))
    for g in twelve:
        vertices = {v for e in g for v in e}
        if sum(triangle(*t) <= g for t in combinations(vertices, 3)) < 6:
            continue
        if next(decompositions(g), None) is None:
            checked_twelve += 1
            if completion_distances(g, 15):
                raise ArithmeticError("surviving twelve-edge chart")
    if (checked_nine, checked_twelve, len(patterns)) != (54, 9, 20) or totals != {13: 40, 16: 26}:
        raise ArithmeticError("unexpected fifteen-single reduction counts")
    with args.output.open('w') as out:
        for pattern in sorted(patterns):
            print(' '.join(''.join(format(x, 'x') for x in t) for t in pattern), file=out)
    print("Verified six-cycle witness; 54 nine-edge charts, 9 twelve-edge charts, 20 patterns")


if __name__ == '__main__':
    main()
