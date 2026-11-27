"""Count exact completions for each admissible first triple, keeping all other choices free."""
import json
from itertools import combinations
from pathlib import Path
from nine_points import closed_sets
from construct15 import validate

ROOT = Path(__file__).resolve().parent


def partitions(points):
    if not points:
        yield ()
        return
    for x,y in combinations(points[1:],2):
        t = (points[0],x,y)
        for tail in partitions(tuple(v for v in points if v not in t)):
            yield (sum(1<<v for v in t),)+tail


def index_partitions():
    hit = {}
    for i,blocks in enumerate(partitions(tuple(range(12)))):
        flag = 1<<i
        for t in blocks:
            hit[t] = hit.get(t,0)|flag
        for a,b in combinations(blocks,2):
            hit[a|b] = hit.get(a|b,0)|flag
    if i+1 != 15400:
        raise ArithmeticError("unexpected partition count")
    return hit


def six_splits():
    groups = []
    for six in combinations(range(12),6):
        s = sum(1<<v for v in six)
        pairs = [(1<<six[0])|(1<<i)|(1<<j) for i,j in combinations(six[1:],2)]
        groups.append((s, [(p,s^p) for p in pairs]))
    return groups


def evaluate(colors, cyclic, index, groups):
    validate(colors)
    closed = set().union(*(closed_sets(m) for m in colors))
    good = {t for t in combinations(range(15),3) if sum(1<<v for v in t) not in closed}
    counts = []
    bounds = []
    witness = None
    while good:
        t = min(good)
        orbit = {tuple(sorted((v+s)%15 for v in t)) for s in range(15)} if cyclic else {t}
        if not orbit <= good:
            raise ArithmeticError("invalid orbit")
        good -= orbit
        a = sum(1<<v for v in t)
        points = [v for v in range(15) if v not in t]
        local = {v:1<<i for i,v in enumerate(points)}
        failed_triples = 0
        cuts = set()
        invalid = set()
        for cut in closed:
            size = bin(cut).count('1')
            if size not in (3,6):
                continue
            overlap = a & cut
            if overlap and not (overlap==a and size==6):
                continue
            rest = cut ^ overlap
            mask = sum(bit for v,bit in local.items() if rest & (1<<v))
            if not overlap and size == 6:
                cuts.add(min(mask,4095 ^ mask))
            else:
                invalid.add(mask)
                failed_triples |= index[mask]
        candidates = ((1<<15400)-1) ^ failed_triples
        failed = failed_triples
        loss = 0
        for cut in cuts:
            loss += bin(candidates & index[cut]).count('1')
            failed |= index[cut]
        lower = bin(candidates).count('1') - loss
        h = {s:sum(x not in invalid and y not in invalid for x,y in pairs)
             for s,pairs in groups}
        weight = sum(n*h[4095^s] for s,n in h.items() if s < (4095^s))
        blocked_weight = sum(h[s]*h[4095^s] for s in cuts)
        if weight - 3*blocked_weight != 3*lower:
            raise ArithmeticError("six-set criterion disagrees with partition counts")
        bounds.extend([lower]*len(orbit))
        exact = 15400-bin(failed).count('1')
        if witness is None or (exact,t) < witness:
            witness = (exact,t)
        counts.extend([exact]*len(orbit))
    return len(counts),min(counts),max(counts),min(bounds),sum(x>0 for x in bounds),witness[1]


def main():
    index = index_partitions()
    groups = six_splits()
    stats = []
    rows = json.loads((ROOT/'k15-witnesses.json').read_text())
    for row in rows:
        colors = [[((u+i)%15,(v+i)%15) for u,v in row['base']] for i in range(15)]
        stats.append(evaluate(colors,True,index,groups))
    idx = min(range(len(rows)),key=lambda i:stats[i][1])
    anchor = stats[idx][5]
    edges = [[((u+i)%15,(v+i)%15) for u,v in rows[idx]['base']] for i in range(15)]
    from check_anchors15 import direct_ok
    fixed = sum(1<<x for x in anchor)
    total = sum(direct_ok(edges,(fixed,)+split)
                for split in partitions(tuple(x for x in range(15) if x not in anchor)))
    if total != stats[idx][1]:
        raise ArithmeticError("direct graph check of minimum failed")
    print("direct graph check, base index, first triple, completions:",idx,anchor,total)
    example = json.loads((ROOT/'k15-dead-anchor.json').read_text())['colors']
    print("cyclic representatives, admissible first triples, minimum, maximum:",
          len(stats),sum(x[0] for x in stats),min(x[1] for x in stats),max(x[2] for x in stats))
    print("minimum union bound and number certified:",min(x[3] for x in stats),sum(x[4] for x in stats))
    print("dead-pair example: count, minimum, maximum, minimum bound, certified, minimizing triple:",evaluate(example,False,index,groups))


if __name__ == "__main__":
    main()
