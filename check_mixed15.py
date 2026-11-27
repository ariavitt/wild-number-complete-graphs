"""Independent orbit check by traversal of the contracted graph for each matching type."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json

from mixed15 import PAIRS,CROSS,ANCHORS,cost,types,swapped_cases
from split15 import choices,construct,find_split
from cyclic import matchings
from itertools import permutations


@lru_cache(None)
def check_type(sig):
    cells = [[7],[0],list(range(1,7)),[8,9],list(range(10,16))]
    edges = [(cells[i].pop(),cells[j].pop()) for i,j in sig]
    projected = [e for e in edges if 7 not in e]
    failures = 0
    for s,h,p,jj in choices(list(range(7)),list(range(8,16)),0,(8,9)):
        for js in permutations(jj):
            blocks = [s,h]+[pair|(1<<j) for pair,j in zip(p,js)]
            group = {v:i for i,b in enumerate(blocks) for v in range(16) if b & (1<<v)}
            parent = list(range(5))
            def root(v):
                while parent[v]!=v:
                    v = parent[v]
                return v
            for a,b in projected:
                parent[root(group[a])] = root(group[b])
            failures += len({root(j) for j in range(5)})!=1
    if failures!=cost(sig):
        raise ArithmeticError((sig,failures,cost(sig)))


def local_types():
    for inside in matchings(tuple(range(8,16))):
        union = set(PAIRS+inside+CROSS)
        # Independently enumerate all perfect matchings of this two-regular graph.
        def generate(free):
            if not free:
                yield ()
                return
            u = min(free)
            for v in sorted(free-{u}):
                if (u,v) in union:
                    for rest in generate(free-{u,v}):
                        yield ((u,v),)+rest
        partitions=set()
        for m in generate(set(range(16))):
            complement=tuple(sorted(union-set(m)))
            pair=tuple(sorted((tuple(sorted(m)),complement)))
            if tuple(sorted(CROSS)) not in pair:
                partitions.add(pair)
        expected={tuple(sorted(pair)) for pair in swapped_cases(tuple(sorted(PAIRS+inside)),CROSS)}
        if partitions!=expected:
            raise ArithmeticError("alternating-cycle enumeration mismatch")
        for pair in partitions:
            for m in pair:
                for a,y in ANCHORS:
                    t=types(a,y)
                    check_type(tuple(sorted(tuple(sorted((t[u],t[v]))) for u,v in m)))


def constructor_test():
    data=json.loads(Path(__file__).with_name("split15-example.json").read_text())
    lift=[]
    for m in data["colors"]:
        omitted,=set(range(15))-{v for e in m for v in e}
        lift.append(tuple(sorted(tuple(sorted(e)) for e in list(m)+[(omitted,15)])))
    count=0
    for i in range(7):
        for j in range(7,15):
            for u,v in swapped_cases(lift[i],lift[j]):
                colors=list(lift)
                colors[i],colors[j]=u,v
                construct(colors,data["left"]+[15])
                construct([[e for e in m if 15 not in e] for m in colors],data["left"])
                count+=1
    print(f"Constructor and direct connectivity checks: {count} swaps on both graph orders")


if __name__=="__main__":
    local_types()
    print("Local matching types checked by graph traversal:",check_type.cache_info().currsize)
    constructor_test()
    example = json.loads(Path(__file__).with_name("mixed15-example.json").read_text())
    if find_split(example["colors"],0) is not None:
        raise ArithmeticError("example belongs to the earlier pure-split class")
    construct(example["colors"])
    print("Archived example: no pure split; ten-edge witness verified")
