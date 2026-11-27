"""Construct nine wild edges from an input list of 13 matching edge lists."""
import argparse
import itertools
import json
from pathlib import Path


def validate(colors):
    if len(colors) != 13:
        raise ValueError("expected 13 color classes")
    vertices = set()
    seen = set()
    for color in colors:
        endpoints = set()
        for u, v in color:
            if type(u) is not int or type(v) is not int or u == v or u in endpoints or v in endpoints:
                raise ValueError("invalid matching edge")
            endpoints.update((u, v))
            edge = tuple(sorted((u, v)))
            if edge in seen:
                raise ValueError("edge appears in two colors")
            seen.add(edge)
        vertices.update(endpoints)
    n = len(vertices)
    if n not in (13, 14) or vertices != set(range(n)) or len(seen) != n*(n-1)//2:
        raise ValueError("expected a complete graph on 0..12 or 0..13")
    return n


def construct(colors):
    n = validate(colors)
    vertices = set(range(13))
    omitted = {}
    closed = set()
    for matching in colors:
        pairs = [(u,v) for u,v in matching if u < 13 and v < 13]
        missing, = vertices.difference(v for edge in pairs for v in edge)
        sums = {0}
        for u, v in pairs:
            mask = (1 << u) | (1 << v)
            sums |= {s | mask for s in sums}
            omitted[tuple(sorted((u,v)))] = missing
        closed.update(sums)
        closed.update(s | (1 << missing) for s in sums)

    four = next(d for d in itertools.combinations(range(13), 4)
                if len(labels := {omitted[edge] for edge in itertools.combinations(d, 2)}) == 6
                and len(labels.intersection(d)) <= 1)
    outside = sorted(vertices.difference(four))
    universe = sum(1 << v for v in outside)
    good = {}
    for triple in itertools.combinations(outside, 3):
        mask = sum(1 << v for v in triple)
        if mask not in closed and universe ^ mask not in closed:
            good[mask] = triple
    for left, a in good.items():
        for right, b in good.items():
            if left & right:
                continue
            c = good.get(universe ^ left ^ right)
            if c is None:
                continue
            wild = [(block[0], v) for block in (four, a, b, c) for v in block[1:]]
            for color in colors:
                components = [{v} for v in range(n)]
                for u,v in itertools.chain(wild, color):
                    first = next(part for part in components if u in part)
                    second = next(part for part in components if v in part)
                    if first is not second:
                        components.remove(second)
                        first.update(second)
                if len(components) != 1:
                    raise ArithmeticError("candidate fails the direct connectivity check")
            return wild
    raise ArithmeticError("no admissible split for the selected four vertices")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("colors", type=Path, help="JSON array of thirteen arrays of vertex pairs")
    args = parser.parse_args()
    print(json.dumps(construct(json.loads(args.colors.read_text()))))
