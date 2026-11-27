"""Certify the ten-edge result for all cyclic K15 colorings and their K16 extensions."""
import argparse
import json
from itertools import combinations
from math import gcd
from pathlib import Path
from cyclic import matchings
from nine_points import SPLITS, TRIPLES, audit, closed_sets, relabel

N = 15
UNITS = [u for u in range(1, N) if gcd(u,N) == 1]
HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "k15-witnesses.json"


def orbit_key(matching):
    return min(tuple(sorted(tuple(sorted((u*a%N, u*b%N))) for a,b in matching))
               for u in UNITS)


def representatives():
    reps = set()
    count = 0
    for base in matchings(tuple(range(1, N))):
        if len({min(b-a, N-(b-a)) for a,b in base}) == 7:
            count += 1
            reps.add(orbit_key(base))
    return count, sorted(reps)


def find_blocks(colors):
    closed = set().union(*(closed_sets(m) for m in colors))
    triples = [sum(1 << v for v in t) for t in combinations(range(N), 3)]
    for a,b in combinations((t for t in triples if t not in closed), 2):
        if a & b or (a|b) in closed:
            continue
        universe = ((1 << N)-1) ^ a ^ b
        points = [v for v in range(N) if universe & (1 << v)]
        global_mask = relabel(TRIPLES, points)
        bad = {t for t,g in global_mask.items()
               if any(s in closed for s in (g, a|g, b|g, universe^g))}
        good, margin = audit(bad)
        if not good:
            continue
        split = next(split for split in SPLITS if all(t not in bad for t in split))
        masks = [a,b]+[global_mask[t] for t in split]
        blocks = [[i for i in range(N) if m & (1 << i)] for m in masks]
        return blocks, margin
    raise ValueError("no partition into five suitable triples")


def verify_blocks(colors, blocks):
    if len(blocks) != 5 or any(len(block) != 3 for block in blocks):
        raise ValueError("expected five triples")
    if sorted(x for block in blocks for x in block) != list(range(N)):
        raise ValueError("not a vertex partition")
    wild = [(a,b) for a,b,c in blocks] + [(a,c) for a,b,c in blocks]
    for t, m in enumerate(colors):
        # Check adjacency directly for both orders, independently of the cut criterion.
        for n in (15, 16):
            adjacency = [set() for _ in range(n)]
            for u,v in wild + m + ([(t,15)] if n == 16 else []):
                adjacency[u].add(v)
                adjacency[v].add(u)
            seen = {0}
            stack = [0]
            while stack:
                more = adjacency[stack.pop()] - seen
                seen.update(more)
                stack.extend(more)
            if len(seen) != n:
                raise ValueError("disconnected color class")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    count, reps = representatives()
    rows = [] if args.generate else json.loads(ARCHIVE.read_text())
    if not args.generate and [tuple(map(tuple, row["base"])) for row in rows] != reps:
        raise ValueError("archive does not cover all representatives")
    positive = 0
    for idx, base in enumerate(reps):
        colors = [[((u+t)%N,(v+t)%N) for u,v in base] for t in range(N)]
        if args.generate:
            blocks, margin = find_blocks(colors)
            positive += margin > 0
            rows.append({"base":base, "blocks":blocks})
        else:
            blocks = rows[idx]["blocks"]
        verify_blocks(colors, blocks)
    if args.generate:
        ARCHIVE.write_text(json.dumps(rows, separators=(",", ":"))+"\n")
        print(f"{positive} recorded anchors with a strictly positive degree margin")
    print(f"{count} cyclic starters, {len(reps)} multiplier orbits, "
          f"{30*len(reps)} connectivity checks for K15/K16 passed")


if __name__ == "__main__":
    main()
