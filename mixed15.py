"""Exact conditional failure counts for a split 8+8 with two colors exchanged."""
from functools import lru_cache
from itertools import combinations, permutations
from cyclic import matchings

A = tuple(range(7))     # vertex 7 is removed from K16
B = tuple(range(8,16))
CROSS = tuple((x,x+8) for x in range(8))
PAIRS = ((0,1),(2,3),(4,5),(6,7))
ANCHORS = [(6,y) for y in combinations(B,2)]


def mask(vs):
    return sum(1<<v for v in vs)


def cut_table():
    # Reference anchor a=0, Y={8,9}; enumerate all 1800 continuations.
    hits = {}
    index = 0
    for pairs in matchings(tuple(range(1,7))):
        for singles in permutations(range(10,16),3):
            blocks = [mask((0,8,9)),mask(set(range(10,16))-set(singles))]
            blocks.extend(mask(p)|(1<<v) for p,v in zip(pairs,singles))
            for s in blocks+[x|y for x,y in combinations(blocks,2)]:
                hits[s] = hits.get(s,0) | (1<<index)
            index += 1
    if index != 1800:
        raise ValueError(index)
    return hits


HITS = cut_table()
CELLS = ((7,), (0,),tuple(range(1,7)),(8,9),tuple(range(10,16)))


@lru_cache(None)
def cost(signature):
    # Any two matchings with the same unordered endpoint-type pairs are
    # isomorphic by a permutation internal to each cell.
    ends = [list(cell) for cell in CELLS]
    edges = []
    for i,j in signature:
        edges.append((ends[i].pop(), ends[j].pop()))
    missing = next(v if u==7 else u for u,v in edges if 7 in (u,v))
    pairs = [mask(e) for e in edges if 7 not in e]
    cuts = [x | (1<<missing) for x in pairs]
    cuts.extend(x|y|z for x,y,z in combinations(pairs,3))
    failed = 0
    for s in cuts:
        failed |= HITS.get(s,0)
    return bin(failed).count("1")


def types(a,y):
    return [0 if x==7 else 1 if x==a else 2 if x<8 else
            3 if x in y else 4 for x in range(16)]


TYPES = [types(a,y) for a,y in ANCHORS]


@lru_cache(None)
def costs(m):
    return [cost(tuple(sorted((min(t[u],t[v]),max(t[u],t[v])) for u,v in m))) for t in TYPES]


def swapped_cases(internal, cross):
    red,blue=set(internal),set(cross)
    union=red|blue
    components=[]
    left=set(range(16))
    while left:
        group={min(left)}
        for _ in range(16):
            for u,v in union:
                if u in group or v in group:
                    group.update((u,v))
        components.append({e for e in union if e[0] in group})
        left-=group
    # Exchanging all colors changes only their names.
    for n in range(1,1<<(len(components)-1)):
        switch=set().union(*(c for i,c in enumerate(components) if n & (1<<i)))
        yield tuple(sorted(red^switch)),tuple(sorted(blue^switch))


def retained_bound(internal_B, y):
    # Conditional on the anchor crossing the cut for every retained color.
    inside = 6*96 + 120*int(y not in internal_B)
    with_left_image = 2 - int(14 in y)
    with_infinity_image = 2 - int(15 in y)
    neither = 7 - with_left_image - with_infinity_image
    return inside + 300*with_left_image + 60*neither


def main():
    from collections import Counter
    histogram = Counter()
    guarantees = []
    for internal_B in matchings(B):
        old = tuple(sorted(PAIRS+internal_B))
        for first,second in swapped_cases(old,CROSS):
            scores = {y:1800 - retained_bound(internal_B, y) - i - j
                      for (_,y),i,j in zip(ANCHORS,costs(first),costs(second))}
            degrees = [sum(s>0 for y,s in scores.items() if v in y) for v in B]
            histogram[sum(s>0 for s in scores.values()),max(degrees)] += 1
            # At most two incident anchors can be closed by retained crossing colors.
            guarantee = max(sorted((s for y,s in scores.items() if v in y),
                                   reverse=True)[2] for v in B)
            if guarantee <= 0:
                raise ArithmeticError((internal_B,first,second,guarantee))
            guarantees.append(guarantee)
    if len(guarantees)!=87:
        raise ArithmeticError("unexpected number of normalized switch cases")
    print("positive candidate pairs / maximum degree / cases:")
    for (edges,degree),count in sorted(histogram.items()):
        print(edges,degree,count)
    print("minimum guaranteed completions for a surviving anchor:",min(guarantees))


if __name__=="__main__":
    main()
