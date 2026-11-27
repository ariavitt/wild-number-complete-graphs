"""Ten-edge witnesses robust under arbitrary refactorization of three color classes."""
import argparse
import json
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from k15 import ARCHIVE, find_blocks

HERE = Path(__file__).resolve().parent
RESULT = HERE / "k15-three-colors.json"
ALL15 = (1 << 15)-1
ALL16 = (1 << 16)-1
INFINITY = 1 << 15
ALL_TRIPLES = tuple(sum(1 << x for x in t) for t in combinations(range(15), 3))


TRIPLE_SET = frozenset(ALL_TRIPLES)

def color_patterns():
    # Translation relabels the omitted vertices (and hence the colors) cyclically.
    return sorted({min(tuple(sorted((x+t)%15 for x in s)) for t in range(15))
                   for s in combinations(range(15), 3)})


def matching_edges(base):
    return [[((u+i)%15,(v+i)%15) for u,v in base] + [(i,15)] for i in range(15)]


def fixed_cuts(colors):
    """For each 3- or 6-set record which original color closes its cut after deletion of 15."""
    closed_by = [0]*(1 << 15)
    for i, matching in enumerate(colors):
        pairs = [(1<<u)|(1<<v) for u,v in matching[:-1]]
        for a in pairs:
            closed_by[a | (1<<i)] |= 1 << i
        for a,b,c in combinations(pairs,3):
            closed_by[a|b|c] |= 1 << i
    return closed_by


def find_partition(colors, closed_by, erased):
    fixed = ALL15 ^ sum(1 << i for i in erased)
    adj = [0]*16
    for i in erased:
        for a,b in colors[i]:
            adj[a] |= 1 << b
            adj[b] |= 1 << a

    @lru_cache(None)
    def can_match(mask):
        if mask == 0:
            return True
        bit = mask & -mask
        rest = mask ^ bit
        choices = adj[bit.bit_length()-1] & rest
        while choices:
            neighbor = choices & -choices
            if can_match(rest ^ neighbor):
                return True
            choices ^= neighbor
        return False

    @lru_cache(None)
    def safe(t):
        if closed_by[t] & fixed:
            return False
        # Odd triple needs vertex 15 inside its even shore; six-set needs it outside.
        shore = (t | INFINITY) if t in TRIPLE_SET else t
        return not (can_match(shore) and can_match(ALL16 ^ shore))

    available = [[] for _ in range(15)]
    for t in ALL_TRIPLES:
        if safe(t):
            available[(t & -t).bit_length()-1].append(t)

    def extend(rest, chosen):
        if not rest:
            return chosen
        i = (rest & -rest).bit_length()-1
        for t in available[i]:
            if t & rest == t and all(safe(t|a) for a in chosen):
                result = extend(rest ^ t, chosen + [t])
                if result is not None:
                    return result
        return None

    answer = extend(ALL15, [])
    can_match.cache_clear()
    safe.cache_clear()
    return answer


def exceptional_witnesses(colors, erased):
    """Cover the actual three-color decompositions when the stronger test fails."""
    edges = {tuple(sorted(e)) for i in erased for e in colors[i]}

    def enumerate_matchings(vertices):
        if not vertices:
            yield frozenset()
            return
        u = min(vertices)
        for v in sorted(vertices - {u}):
            if (u,v) in edges:
                for rest in enumerate_matchings(vertices - {u,v}):
                    yield rest | {(u,v)}

    matchings = list(enumerate_matchings(set(range(16))))
    ids = {m:i for i,m in enumerate(matchings)}
    retained = [m for i,m in enumerate(colors) if i not in erased]
    from nine_points import closed_sets
    forbidden = [closed_sets([e for e in m if 15 not in e]) for m in matchings]
    alternatives = []
    tests = []
    for i, first in enumerate(matchings):
        for j in range(i+1,len(matchings)):
            second = matchings[j]
            if first & second:
                continue
            third = frozenset(edges - first - second)
            k = ids.get(third)
            if k is None or k <= j:
                continue
            bad = forbidden[i] | forbidden[j] | forbidden[k]
            if any(not bad.intersection(cuts) for cuts in tests):
                continue
            projected = [[e for e in m if 15 not in e] for m in retained+[first,second,third]]
            blocks,_ = find_blocks(projected)
            masks = [sum(1 << v for v in block) for block in blocks]
            alternatives.append(masks)
            tests.append(set(masks) | {a|b for a,b in combinations(masks,2)})
    if not alternatives:
        raise ArithmeticError("no proper decomposition tested")
    return alternatives


def generate():
    rows = json.loads(ARCHIVE.read_text())
    patterns = color_patterns()
    output = []
    for index, row in enumerate(rows):
        colors = matching_edges(row["base"])
        closed_by = fixed_cuts(colors)
        witnesses = []
        for erased in patterns:
            blocks = find_partition(colors, closed_by, erased)
            witnesses.append({"common": blocks} if blocks else
                             {"alternatives": exceptional_witnesses(colors, erased)})
        output.append(witnesses)

    return {"erased_patterns":patterns, "bases":[r["base"] for r in rows],
            "block_masks":output}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=RESULT)
    args = parser.parse_args()
    args.output.write_text(json.dumps(generate(), separators=(",", ":")) + "\n")
