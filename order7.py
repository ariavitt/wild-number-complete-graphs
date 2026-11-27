"""Exact enumeration for minimum K15 colorings admitting a vertex symmetry of order 7."""
from collections import defaultdict
from itertools import combinations
from random import Random
import json
from pathlib import Path
import argparse
from cyclic import matchings

FIXED = [(i,i+7) for i in range(7)]


def shift(v,t):
    return 14 if v == 14 else v//7*7+(v+t)%7


def translate(m,t):
    return tuple(tuple(sorted((shift(a,t),shift(b,t)))) for a,b in m)


def catalog():
    edges = set(combinations(range(15),2)) - set(FIXED)
    labels = {}
    while edges:
        e = min(edges)
        orbit = {translate([e],t)[0] for t in range(7)}
        label = 1 << (len(labels)//7)
        labels.update(dict.fromkeys(orbit,label))
        edges.difference_update(orbit)
    sets = []
    for missing in (0,7):
        by_mask = defaultdict(list)
        for m in matchings(tuple(v for v in range(15) if v!=missing)):
            flags = {labels.get(e,0) for e in m}
            if len(flags)==7 and 0 not in flags:
                by_mask[sum(flags)].append(m)
        sets.append(by_mask)
    return sets


def connected(blocks,m):
    # Compute the component of the first contracted block using the matching edges.
    component = [1<<i for i in range(5)]
    for x,y in m:
        a,b = blocks[x],blocks[y]
        if component[a] != component[b]:
            union = component[a]|component[b]
            for i in range(5):
                if union & (1<<i):
                    component[i] = union
    return component[0]==31


def cut_labels():
    labels = {}
    label_count = 0
    for size in (3,6):
        for vertices in combinations(range(15),size):
            mask = sum(1<<v for v in vertices)
            if mask in labels:
                continue
            for t in range(7):
                labels[sum(1<<shift(v,t) for v in vertices)] = 1<<label_count
            label_count += 1
    return labels


def forbidden(m, labels):
    # A closed triple is the omitted vertex with one pair. A closed six-set
    # consists of three pairs. The orbit label tests all seven translates.
    missing, = set(range(15)) - {v for e in m for v in e}
    pairs = [(1<<u)|(1<<v) for u,v in m]
    result = 0
    for edge in pairs:
        result |= labels[edge|(1<<missing)]
    for x,y,z in combinations(pairs,3):
        result |= labels[x|y|z]
    return result


ARCHIVE = Path(__file__).with_name("order7-partitions.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate",action="store_true")
    parser.add_argument("--anchors",action="store_true")
    args = parser.parse_args()
    left,right = catalog()
    labels = cut_labels()
    full = (1<<14)-1
    groups = [([forbidden(m,labels) for m in ms],
               [forbidden(m,labels) for m in right[full^s]])
              for s,ms in left.items() if full^s in right]
    total = sum(len(a)*len(b) for a,b in groups)
    print("compatible mask pairs:",len(groups),"normalized colorings:",total,flush=True)
    if args.anchors:
        anchors = sorted({min(tuple(sorted(14 if v==14 else 7*((v//7)^swap)+(k*v+t)%7
                                for v in triple))
                              for swap in (0,1) for k in range(1,7) for t in range(7))
                          for triple in combinations(range(15),3)})
        file = ARCHIVE.with_name("order7-anchors.json")
    else:
        anchors = [()]
        file = ARCHIVE
    data = {} if args.generate else json.loads(file.read_text())
    for anchor in anchors:
        key = ",".join(map(str,anchor))
        archive = None if args.generate else (data[key] if args.anchors else data)
        witnesses, eligible = cover(anchor,groups,labels,archive)
        print(anchor, eligible, "colorings covered by",len(witnesses),"partitions",flush=True)
        if args.generate:
            if args.anchors:
                data[key] = witnesses
            else:
                data = witnesses
    if args.generate:
        file.write_text(json.dumps(data,separators=(",",":"))+"\n")


def cover(anchor,groups,labels,archive):
    anchor_flag = labels[sum(1<<v for v in anchor)] if anchor else 0
    remaining = []
    for a,b in groups:
        valid_b = sum(1<<j for j,sig in enumerate(b) if not sig & anchor_flag)
        remaining.append([valid_b if not sig & anchor_flag else 0 for sig in a])
    if anchor and forbidden(FIXED,labels) & anchor_flag:
        remaining = []
    rng = Random(71315)
    generate = archive is None
    if generate:
        archive = []
    count = sum(bin(row).count("1") for rows in remaining for row in rows)
    eligible = count
    trials = 0
    while count:
        if generate:
            if trials >= 2000:
                raise RuntimeError(f"{count} colorings still lack a witness")
            vertices = [v for v in range(15) if v not in anchor]
            rng.shuffle(vertices)
            vertices = list(anchor) + vertices
        else:
            if trials >= len(archive):
                raise ValueError(f"incomplete archive: {count} cases uncovered")
            vertices = archive[trials]
            if sorted(vertices)!=list(range(15)) or tuple(vertices[:len(anchor)]) != anchor:
                raise ValueError("invalid witness")
        trials += 1
        block = {v:i//3 for i,v in enumerate(vertices)}
        if not connected(block,FIXED):
            continue
        triples = [sum(1<<v for v in vertices[i:i+3]) for i in range(0,15,3)]
        tests = 0
        for t in triples:
            tests |= labels[t]
        for x,y in combinations(triples,2):
            tests |= labels[x|y]
        before = count
        for (aa,bb),rows in zip(groups,remaining):
            if not any(rows):
                continue
            good_b = sum(1<<j for j,m in enumerate(bb) if not (m & tests))
            if good_b:
                for i,m in enumerate(aa):
                    if rows[i] & good_b and not (m & tests):
                        count -= bin(rows[i] & good_b).count("1")
                        rows[i] &= ~good_b
        if generate and count < before:
            archive.append(vertices)
    return archive,eligible


if __name__ == "__main__":
    main()
