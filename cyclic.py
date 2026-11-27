"""Enumerate translation-invariant colorings of K13 and certify nine wild edges."""
import argparse
import itertools
import json
from pathlib import Path

N = 13
HERE = Path(__file__).resolve().parent
FILE = HERE / "cyclic-witnesses.json"


def matchings(points):
    if not points:
        yield ()
        return
    first, rest = points[0], points[1:]
    for j, partner in enumerate(rest):
        for tail in matchings(rest[:j] + rest[j+1:]):
            yield ((first, partner),) + tail


def canonical(matching):
    return min(tuple(sorted(tuple(sorted((k*a % N, k*b % N))) for a, b in matching))
               for k in range(1, N))


def starters():
    count = 0
    reps = set()
    for pairs in matchings(tuple(range(1, N))):
        if len({min(b-a, N-(b-a)) for a,b in pairs}) == 6:
            count += 1
            reps.add(canonical(pairs))
    return count, sorted(reps)


def works(pairs, wild):
    if len(wild) != 9 or len(set(wild)) != 9 or any(not 0 <= a < b < N for a,b in wild):
        return False
    for t in range(N):
        neighbors = [set() for _ in range(N)]
        for a,b in itertools.chain(wild, (((u+t) % N, (v+t) % N) for u,v in pairs)):
            neighbors[a].add(b)
            neighbors[b].add(a)
        seen, stack = {0}, [0]
        while stack:
            for v in neighbors[stack.pop()] - seen:
                seen.add(v)
                stack.append(v)
        if len(seen) != N:
            return False
    return True


def witness(pairs):
    # Try four components of sizes 4,3,3,3. Fix 0 in the four-set as a search heuristic.
    vertices = set(range(1, N))
    for extra in itertools.combinations(sorted(vertices), 3):
        four = (0,) + extra
        rest = sorted(vertices - set(extra))
        for xs in itertools.combinations(rest[1:], 2):
            a = (rest[0],) + xs
            six = sorted(set(rest)-set(a))
            for ys in itertools.combinations(six[1:], 2):
                b = (six[0],) + ys
                c = sorted(set(six)-set(b))
                wild = [(g[0], v) for g in (four,a,b,c) for v in g[1:]]
                if works(pairs,wild):
                    return wild
    raise RuntimeError(f"no witness in search family for {pairs}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    count, reps = starters()
    if args.generate:
        records = [{"base": p, "wild": witness(p)} for p in reps]
        FILE.write_text(json.dumps(records, separators=(",", ":")) + "\n")
    rows = json.loads(FILE.read_text())
    saved = [tuple(map(tuple, row["base"])) for row in rows]
    if saved != reps:
        raise ValueError("witness list does not cover the enumerated orbits")
    for p,row in zip(reps, rows):
        if not works(p,list(map(tuple,row["wild"]))):
            raise ValueError(f"invalid wild set for {p}")
    print(f"{count} starters; {len(reps)} multiplier orbits; "
          f"{13*len(reps)} connectivity checks passed")


if __name__ == "__main__":
    main()
