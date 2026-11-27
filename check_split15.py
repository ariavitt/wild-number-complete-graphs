"""Replay finite checks for the 7+8 argument on the archived asymmetric example."""
import json
from itertools import combinations, permutations
from pathlib import Path
from fractions import Fraction
from split15 import choices, completions, construct, mask, split_coloring
from nine_points import closed_sets


def connected_partition(colors, blocks):
    for m in colors:
        reached = blocks[0]
        for _ in range(4):
            adjacent = reached
            for u,v in m:
                if reached & (1<<u): adjacent |= 1<<v
                if reached & (1<<v): adjacent |= 1<<u
            reached = 0
            for b in blocks:
                if b & adjacent: reached |= b
        if reached != (1<<15)-1:
            return False
    return True


def color_profiles(lift):
    result = []
    for i,m in enumerate(lift):
        profile = []
        for j,t in enumerate(lift):
            if i == j: continue
            groups = [{v} for v in range(16)]
            for u,v in m+t:
                a = next(g for g in groups if u in g)
                b = next(g for g in groups if v in g)
                if a is not b:
                    groups.remove(b)
                    a.update(b)
            profile.append(tuple(sorted(map(len,groups))))
        result.append(tuple(sorted(profile)))
    return result


def main():
    example = json.loads(Path(__file__).with_name("split15-example.json").read_text())
    colors = example["colors"]
    left,right,closed = split_coloring(colors,example["left"])
    anchors = [(a,y) for a in left for y in combinations(right,2)
               if ((1<<a)|mask(y)) not in closed]
    counts = [sum(1 for _ in completions(left,right,closed,a,y)) for a,y in anchors]
    if len(anchors)<112 or min(counts)<48:
        raise ArithmeticError("lower bound violated")
    a,y = anchors[0]
    color_cuts = [closed_sets(m) for m in colors]
    forbidden = [0,0,0]
    direct = 0
    for s,h,p,jj in choices(left,right,a,y):
        left_six = mask(left)^(1<<a)
        for pair in p:
            for j in jj:
                q = mask(jj)^(1<<j)
                cuts = [s|pair|(1<<j), (left_six^pair)|q, h|pair|(1<<j)]
                for k,cut in enumerate(cuts):
                    forbidden[k] += sum(cut in fam for fam in color_cuts)
        for js in permutations(jj):
            blocks = [s,h]+[pair|(1<<j) for pair,j in zip(p,js)]
            direct += connected_partition(colors,blocks)
    if forbidden != [228,228,420] or direct!=counts[0]:
        raise ArithmeticError((forbidden,direct,counts[0]))
    mean = 9*(2*Fraction(19,225)+Fraction(14,90))
    if mean!=Fraction(73,25) or 300*(6-2*mean)!=48:
        raise ArithmeticError("arithmetic mismatch")
    lift = []
    for m in colors:
        missing, = set(range(15))-{v for e in m for v in e}
        lift.append(m+[[missing,15]])
    if len(set(color_profiles(lift)))!=15:
        raise ArithmeticError("example has indistinguishable profiles")
    construct(colors,left)
    construct(lift,left+[15])
    print(f"{len(anchors)} admissible anchors, minimum {min(counts)} and total {sum(counts)} partitions")
    print(f"first anchor: violations {forbidden}, {direct}/1800 direct connectivity checks passed")
    print("15 distinct color profiles; K15 and K16 constructors passed")


if __name__ == "__main__":
    main()
