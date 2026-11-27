"""Second verification: enumerate by edge orbits and check cuts on all lifted matchings."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
import argparse


def advance(e):
    def step(v):
        if v == 14:
            return v
        return 7*(v//7)+(v+1)%7
    return tuple(sorted(map(step,e)))


def check(partitions,anchor):
    edge_list = list(combinations(range(15),2))
    crosses = dict.fromkeys(edge_list,0)
    for i, vertices in enumerate(partitions):
        if sorted(vertices) != list(range(15)):
            raise ValueError("invalid partition")
        if anchor and set(vertices[:3]) != anchor:
            raise ValueError("wrong first triple")
        groups = [set(vertices[j:j+3]) for j in range(0,15,3)]
        cuts = groups + [s|t for s,t in combinations(groups,2)]
        for j,shore in enumerate(cuts):
            for e in edge_list:
                if (e[0] in shore) != (e[1] in shore):
                    crosses[e] |= 1 << (15*i+j)

    eligibility_bit = 1 << len(partitions)
    anchor_cut = 1 << (15*len(partitions))
    for e in edge_list:
        if not anchor or ((e[0] in anchor) != (e[1] in anchor)):
            crosses[e] |= anchor_cut

    @lru_cache(None)
    def witnesses(edges):
        hits = 2*anchor_cut-1
        for _ in range(7):
            covered = 0
            for e in edges:
                covered |= crosses[e]
            hits &= covered
            edges = tuple(map(advance,edges))
        return (eligibility_bit if hits & anchor_cut else 0) | sum(1<<i for i in range(len(partitions)) if ((hits>>(15*i))&32767)==32767)

    fixed = tuple((j,j+7) for j in range(7))
    fixed_ok = witnesses(fixed)
    remaining = set(edge_list)-set(fixed)
    orbits = []
    while remaining:
        edge = min(remaining)
        orbit = []
        for _ in range(7):
            remaining.remove(edge)
            orbit.append(edge)
            edge = advance(edge)
        orbits.append(orbit)

    def starts(indices, omitted):
        def visit(k,used,edges):
            if k == len(indices):
                yield witnesses(tuple(edges))
                return
            for e in orbits[indices[k]]:
                occupied = (1<<e[0])|(1<<e[1])
                if not occupied & used:
                    yield from visit(k+1,used|occupied,edges+[e])
        yield from visit(0,1<<omitted,[])

    total = 0
    eligible = 0
    for first in combinations(range(len(orbits)),7):
        left = list(starts(first,0))
        if not left:
            continue
        complement = [i for i in range(len(orbits)) if i not in first]
        right = list(starts(complement,7))
        for a in left:
            for b in right:
                common = fixed_ok & a & b
                if not common & eligibility_bit:
                    continue
                eligible += 1
                if not common & (eligibility_bit-1):
                    raise ArithmeticError("coloring without an archived certificate")
        total += len(left)*len(right)
    if total != 797448:
        raise ValueError(f"unexpected number of colorings: {total}")
    print(f"{sorted(anchor)}: {eligible}/{total} admissible cases certified",flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anchors",action="store_true")
    args = parser.parse_args()
    if not args.anchors:
        check(json.loads(Path(__file__).with_name("order7-partitions.json").read_text()),set())
        return
    archive = json.loads(Path(__file__).with_name("order7-anchors.json").read_text())
    covered = set()
    for key,partitions in archive.items():
        anchor = set(map(int,key.split(",")))
        if len(anchor)!=3 or not anchor <= set(range(15)):
            raise ValueError("bad first triple")
        check(partitions,anchor)
        for s in (0,1):
            for k in range(1,7):
                for t in range(7):
                    covered.add(tuple(sorted(14 if v==14 else ((v//7)^s)*7+(k*v+t)%7 for v in anchor)))
    if covered != set(combinations(range(15),3)):
        raise ValueError("anchor orbits do not cover all triples")


if __name__ == "__main__":
    main()
