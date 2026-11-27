"""Check the proposed bad-triple list against actual matching cuts on example colorings."""
import json
from itertools import combinations
from pathlib import Path
from nine_points import TRIPLES, audit, closed_sets, relabel

HERE = Path(__file__).resolve().parent


def inspect(colors, stats):
    closed = set().union(*(closed_sets(m) for m in colors))
    edge_colors = {tuple(sorted(e)): c for c,m in enumerate(colors) for e in m}
    for four in combinations(range(13), 4):
        used = {edge_colors[e] for e in combinations(four, 2)}
        special = used.intersection(four)
        if len(used) != 6 or len(special) > 1:
            continue
        outside = sorted(set(range(13))-set(four))
        universe = sum(1 << v for v in outside)
        bad_list = []
        light_degree = dict.fromkeys(outside, 0)
        ordinary_degree = dict.fromkeys(outside, 0)
        w = None
        for c, matching in enumerate(colors):
            edges = [(1 << x)|(1 << y) for x,y in matching if x in outside and y in outside]
            if c in outside:
                bad_list.extend(edge | (1 << c) for edge in edges)
            if c in special:
                w, = [v for v in outside if not any(e & (1 << v) for e in edges)]
            if c not in used:
                degrees = light_degree if c in outside else ordinary_degree
                for v in outside:
                    degrees[v] += sum(bool(e & (1 << v)) for e in edges)
            for edge_triple in combinations(edges, 3):
                bad_list.append(universe ^ (edge_triple[0]|edge_triple[1]|edge_triple[2]))
        lifted = relabel(TRIPLES, outside)
        direct = {t for t,g in lifted.items()
                  if g in closed or (universe ^ g) in closed}
        actual = {lifted[t] for t in direct}
        if actual != set(bad_list) or len(bad_list) != 34 + len(special):
            raise ArithmeticError("cut definition and list disagree")
        good, _ = audit(direct)
        for v in outside:
            predicted = (2 + int(v in used) + 10 - len(special) + 3*int(v == w)
                         + light_degree[v] - ordinary_degree[v])
            if predicted != sum(bool(t & (1 << v)) for t in bad_list):
                raise ArithmeticError("local multiplicity disagrees with matching edges")
        if special:
            label = "k=1, heavy" if w in used else "k=1, light"
        else:
            label = "k=0"
        if good < (10 if not special else 1):
            raise ArithmeticError("violated the predicted bound on good splits")
        stats.setdefault(label, []).append(good)


if __name__ == "__main__":
    stats = {}
    for row in json.loads((HERE / "cyclic-witnesses.json").read_text()):
        colors = [[((u+t)%13, (v+t)%13) for u,v in row["base"]] for t in range(13)]
        inspect(colors, stats)
    for key, values in sorted(stats.items()):
        print(f"{key}: {len(values)} four-sets checked, minimum {min(values)} good splits")
