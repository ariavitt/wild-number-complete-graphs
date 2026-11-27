"""Verify the local count and the concrete anchor obstructions by direct connectivity."""
import json
from itertools import combinations, product
from math import comb
from k15 import ARCHIVE
from nine_points import TRIPLES, SPLITS, audit, relabel, closed_sets
from recolor15 import matching_edges


def local_bound():
    # miss is the location of the vertex omitted by this matching on K15.
    for miss in ("A","B","U"):
        for p,q,r in product(range(2),range(2),range(3)):
            if (p+q+r > 2 or 2*p+r > 3-(miss=="A") or 2*q+r > 3-(miss=="B")
                    or (p and miss=="A") or (q and miss=="B")):
                continue
            m = 1 + (miss != "U") + p+q+r
            cost = (miss == "U")*m + comb(m,3)
            if r == 0:
                if miss != "A":
                    cost += m if p else 1
                if miss != "B":
                    cost += m if q else 1
            upper = (6 if miss == "U" else 2) + 7*(p+q) + 3*r - 3*(r==1)
            if 2*cost > upper:
                raise ArithmeticError((miss,p,q,r,cost,upper))
    bound = (6*2+9*6+7*6+3*9-3)//2
    print(f"at most {bound} forbidden incidences; at least {84-bound} third triples")


def direct_ok(colors, masks):
    # A block is made connected by its tree. Contract each block, then traverse.
    block = {u:i for i,m in enumerate(masks) for u in range(15) if m & (1<<u)}
    if len(block) != 15 or sum(bin(m).count("1") for m in masks)!=15:
        raise ValueError("invalid block partition")
    for m in colors:
        links = [set() for _ in masks]
        for u,v in m:
            i,j = block[u],block[v]
            links[i].add(j)
            links[j].add(i)
        seen, stack = {0},[0]
        while stack:
            more = links[stack.pop()] - seen
            seen.update(more)
            stack.extend(more)
        if len(seen) != len(masks):
            return False
    return True


def anchor_example(colors, a, b):
    u = 32767 ^ a ^ b
    lift = relabel(TRIPLES,[i for i in range(15) if u & (1<<i)])
    closed = set().union(*(closed_sets(m) for m in colors))
    if {a,b,a|b} & closed:
        raise ValueError("inadmissible anchor pair")
    bad = {t for t,g in lift.items() if {g,a|g,b|g,u^g} & closed}
    good, margin = audit(bad)
    direct = sum(direct_ok(colors,[a,b]+[lift[t] for t in split]) for split in SPLITS)
    if good != direct:
        raise ArithmeticError("direct connectivity and cuts disagree")
    thirds = [g for g in lift.values() if direct_ok(colors,[a,b,g,u^g])]
    return direct, margin, thirds


if __name__ == "__main__":
    local_bound()
    base = json.loads(ARCHIVE.read_text())[0]["base"]
    colors = [m[:-1] for m in matching_edges(base)]
    for b, expected in [(52,(26,-1173)), (8212,(41,699))]:
        good, margin, thirds = anchor_example(colors,11,b)
        if (good,margin)!=expected:
            raise ArithmeticError("anchor example mismatch")
        print(f"anchors 11/{b}: {len(thirds)} thirds, {good} complete splits, margin {margin}")
        if b == 52:
            u = 32767 ^ 11 ^ b
            if 1344 not in thirds or any(
                direct_ok(colors,[11,b,1344,d,u^1344^d])
                for d in (sum(1<<i for i in t) for t in combinations(
                    [i for i in range(15) if (u^1344) & (1<<i)],3))):
                raise ArithmeticError("the claimed dead third triple has a completion")

    from construct15 import validate
    dead = json.loads(ARCHIVE.with_name("k15-dead-anchor.json").read_text())
    colors = dead["colors"]
    if validate(colors) != 15:
        raise ValueError("expected K15")
    a,b = [sum(1<<i for i in t) for t in dead["anchors"]]
    good, margin, thirds = anchor_example(colors,a,b)
    if (good,margin,len(thirds)) != (0,-4653,33):
        raise ArithmeticError("failed to reproduce the dead anchor pair")
    working = [sum(1<<i for i in t) for t in dead["working_partition"]]
    repaired, _, _ = anchor_example(colors,*working[:2])
    if repaired != 39 or not direct_ok(colors,working):
        raise ArithmeticError("alternate certificate failed")
    print("Explicit coloring: dead pair 0/280, 33 eligible thirds; repaired pair 39/280")
