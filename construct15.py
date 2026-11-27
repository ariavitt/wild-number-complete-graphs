"""Find eleven common edges for any input minimum proper coloring of K15 or K16."""
import argparse
import json
from itertools import combinations
from pathlib import Path
from nine_points import closed_sets


def validate(colors):
    if len(colors) != 15 or any(len(m) not in (7, 8) for m in colors):
        raise ValueError("expected 15 matching edge lists for K15 or K16")
    n = 15 if len(colors[0]) == 7 else 16
    edges = set()
    for matching in colors:
        vertices = set()
        for u,v in matching:
            if type(u) is not int or type(v) is not int or not 0 <= u < n or not 0 <= v < n:
                raise ValueError("invalid vertex label")
            pair = tuple(sorted((u,v)))
            if u == v or u in vertices or v in vertices or pair in edges:
                raise ValueError("not a proper coloring of a simple graph")
            vertices.update((u,v))
            edges.add(pair)
    if len(edges) != n*(n-1)//2:
        raise ValueError("incomplete coloring")
    return n


def construct(colors):
    n = validate(colors)
    closed = set()
    for m in colors:
        closed.update(closed_sets([(u,v) for u,v in m if u < 15 and v < 15]))
    triples = [sum(1 << i for i in t) for t in combinations(range(15), 3)]
    for a,b in combinations((t for t in triples if t not in closed), 2):
        if a & b or (a|b) in closed:
            continue
        rest = ((1 << 15)-1) ^ (a|b)
        outside = [i for i in range(15) if rest & (1 << i)]
        for four in combinations(outside, 4):
            c = sum(1 << i for i in four)
            d = rest ^ c
            if any(t in closed for t in (c,d,a|c,b|c)):
                continue
            wild = []
            for mask in (a,b,c,d):
                root, *others = [i for i in range(15) if mask & (1 << i)]
                wild.extend((root,v) for v in others)
            # Directly verify the result on the entire input graph.
            for m in colors:
                adj = [set() for _ in range(n)]
                for u,v in wild + list(m):
                    adj[u].add(v)
                    adj[v].add(u)
                seen = {0}
                stack = [0]
                while stack:
                    more = adj[stack.pop()] - seen
                    seen.update(more)
                    stack.extend(more)
                if len(seen) != n:
                    raise ArithmeticError("disconnected certificate")
            return wild
    raise ArithmeticError("no suitable 3,3,4,5 partition")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coloring", type=Path, help="JSON array of 15 matching edge lists")
    args = parser.parse_args()
    print(json.dumps(construct(json.loads(args.coloring.read_text()))))
