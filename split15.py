"""Find ten common edges in a 7+8 split coloring with at most two mixed colors; all labels may be permuted."""
import argparse
import json
from itertools import combinations, permutations
from pathlib import Path

from construct15 import validate
from cyclic import matchings


def mask(points):
    return sum(1 << i for i in points)


def find_split(colors, maximum_mixed=2):
    """Find a qualifying cut, considering complementary 8+8 cuts just once."""
    n = validate(colors)
    for vertices in combinations(range(n),n-8):
        if n == 16 and vertices[0] != 0:
            break
        side = set(vertices)
        mixed = 0
        for m in colors:
            u,v = m[0]
            first = (u in side) == (v in side)
            if any(((x in side) == (y in side)) != first for x,y in m[1:]):
                mixed += 1
            if mixed > maximum_mixed:
                break
        else:
            return vertices
    return None


def split_coloring(colors, left):
    n = validate(colors)
    if len(set(left)) != len(left) or len(left) != n-8 or not set(left) <= set(range(n)):
        raise ValueError("expected a side of size n-8 with distinct vertex labels")
    left = set(left)
    right = set(range(n)) - left
    mixed = [c for c in colors if len({(u in left) == (v in left) for u,v in c}) > 1]
    if len(mixed) > 2:
        raise ValueError("expected at most two mixed colors")
    removed = max(left) if n == 16 else None
    left.discard(removed)
    vertices = left | right
    closed = set()
    for color in colors:
        pairs = [(u,v) for u,v in color if removed not in (u,v)]
        missing, = vertices - {v for e in pairs for v in e}
        subsets = {0, 1<<missing}
        for e in pairs:
            edge = mask(e)
            subsets |= {s|edge for s in subsets}
        closed |= subsets
    return sorted(left), sorted(right), closed


def choices(left, right, a, y):
    for pairs in matchings(tuple(v for v in left if v != a)):
        for singles in combinations(sorted(set(right)-set(y)), 3):
            s = mask(set(right)-set(y)-set(singles))
            mixed = (1<<a)|mask(y)
            pm = [mask(pair) for pair in pairs]
            yield s, mixed, pm, singles


def completions(left,right,closed,a,y):
    for s,h,p,singles in choices(left,right,a,y):
        for js in permutations(singles):
            blocks = [s,h]+[pair|(1<<j) for pair,j in zip(p,js)]
            if any(b in closed for b in blocks):
                continue
            if all((b|c) not in closed for b,c in combinations(blocks,2)):
                yield blocks


def construct(colors,left=None):
    if left is None:
        left = find_split(colors)
        if left is None:
            raise ValueError("no balanced cut with at most two mixed colors")
    side,other,closed = split_coloring(colors,left)
    parts = set(left)
    mixed = [c for c in colors if len({(u in parts)==(v in parts) for u,v in c})>1]
    if mixed:
        used = {v for c in mixed for e in c if set(e).issubset(side) for v in e}
        a, = set(side)-used
    else:
        a = side[0]
    blocks = next(blocks for y in combinations(other,2) if ((1<<a)|mask(y)) not in closed
                  for blocks in completions(side,other,closed,a,y))
    wild = []
    for b in blocks:
        root,*tail = [v for v in side+other if (1<<v)&b]
        wild.extend((root,v) for v in tail)
    n = validate(colors)
    for m in colors:
        reached = {0}
        for _ in range(n):
            for u,v in wild+list(m):
                if u in reached or v in reached:
                    reached.update((u,v))
        if len(reached)!=n:
            raise ArithmeticError("disconnected witness")
    return wild


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path,help="JSON object with colors and left vertex list")
    args = parser.parse_args()
    data = json.loads(args.file.read_text())
    print(json.dumps(construct(data["colors"],data.get("left"))))
