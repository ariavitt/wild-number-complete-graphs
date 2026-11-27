"""Verify robust partitions by enumerating perfect matchings and joining the five blocks."""
from collections import Counter
import json
from itertools import combinations

from k15 import representatives
from recolor15 import RESULT, matching_edges


def completions(neighbors, remaining, prefix=()):
    if not remaining:
        yield prefix
        return
    first = remaining & -remaining
    u = first.bit_length()-1
    rest = remaining ^ first
    for v in neighbors[u]:
        if rest & (1 << v):
            yield from completions(neighbors, rest ^ (1 << v), prefix + ((u,v),))


def connected(matching, block_of):
    # The infinity vertex has a single incident matching edge. Removing it preserves
    # connectivity on the other 15 vertices, once it is added back as a leaf.
    components = [1 << i for i in range(5)]
    for u,v in matching:
        if 15 in (u,v):
            continue
        a,b = block_of[u],block_of[v]
        merged = components[a] | components[b]
        if components[a] != components[b]:
            for i in range(5):
                if merged & (1 << i):
                    components[i] = merged
    return components[0] == 31


def verify():
    data = json.loads(RESULT.read_text())
    count, reps = representatives()
    if [tuple(map(tuple,b)) for b in data["bases"]] != reps:
        raise ValueError("incomplete base coverage")
    patterns = [tuple(p) for p in data["erased_patterns"]]
    translated = {tuple(sorted((t+x)%15 for x in p)) for p in patterns for t in range(15)}
    if translated != set(combinations(range(15),3)) or len(set(patterns)) != len(patterns):
        raise ValueError("incomplete set of erased patterns")
    rows = data["block_masks"]
    if len(rows) != len(reps):
        raise ValueError("incomplete witness array")
    histogram = Counter()
    exceptional = 0
    decompositions = 0
    retained_checks = 0
    for base, row in zip(reps, rows):
        colors = matching_edges(base)
        if len(row) != len(patterns):
            raise ValueError("incomplete witness row")
        for p, entry in zip(patterns,row):
            common = "common" in entry
            alternatives = [entry["common"]] if common else entry["alternatives"]
            if not alternatives:
                raise ValueError("empty witness collection")
            exceptional += not common
            neighbors = [[] for _ in range(16)]
            for i in p:
                for u,v in colors[i]:
                    neighbors[u].append(v)
                    neighbors[v].append(u)
            possible = list(completions(neighbors,(1<<16)-1))
            if len(possible) < 3:
                raise ValueError("enumeration missed an original matching")
            histogram[len(possible)] += 1
            enc = [sum(1 << (16*u+v) for u,v in m) for m in possible]
            lookup = {s:i for i,s in enumerate(enc)}
            all_edges = 0
            for mask in enc:
                all_edges |= mask
            triples = []
            for i,j in combinations(range(len(enc)),2):
                if enc[i] & enc[j]:
                    continue
                k = lookup.get(all_edges ^ enc[i] ^ enc[j])
                if k is not None and j < k:
                    triples.append((i,j,k))
            if not triples:
                raise ValueError("original three-color decomposition is missing")
            decompositions += len(triples)
            remaining = set(triples)
            for masks in alternatives:
                blocks = [[x for x in range(15) if m & (1<<x)] for m in masks]
                if (len(blocks)!=5 or any(len(b)!=3 for b in blocks) or
                        sorted(x for b in blocks for x in b)!=list(range(15))):
                    raise ValueError("invalid triple partition")
                block_of = {x:i for i,b in enumerate(blocks) for x in b}
                for i,m in enumerate(colors):
                    if i not in p:
                        retained_checks += 1
                        if not connected(m,block_of):
                            raise ValueError("disconnected retained color")
                accepted = {i for i,m in enumerate(possible) if connected(m,block_of)}
                if common and len(accepted) != len(possible):
                    raise ValueError("not a common witness")
                remaining = {s for s in remaining if not set(s).issubset(accepted)}
            if remaining:
                raise ValueError(f"uncovered decomposition: {p}, {base}")
    templates = sum(histogram.values())
    replacements = sum(n*k for n,k in histogram.items())
    print(f"{count} starters, {len(reps)} bases, {len(patterns)} patterns, {templates} templates")
    print(f"{templates-exceptional} common-witness templates, {exceptional} checked by decompositions")
    print(f"{retained_checks} retained-color checks, {replacements} candidate matching occurrences")
    print(f"{decompositions} unordered decompositions across templates (overlap possible)")
    print(f"replacement matchings per template: {min(histogram)}..{max(histogram)}")


if __name__ == "__main__":
    verify()
