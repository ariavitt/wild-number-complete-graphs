"""Check every exterior completion of the archived 33-edge residual graph."""
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from random import Random

from check_recolor15 import completions, connected
from k15 import find_blocks
from nine_points import closed_sets


def exterior_lines(edges):
    """Exact cover by triples. Branch on an uncovered pair of least support."""
    pairs = sorted(edges)
    options = [[] for _ in pairs]
    for t in combinations(range(15), 3):
        incident = list(combinations(t, 2))
        if not all(e in edges for e in incident):
            continue
        indices = [pairs.index(e) for e in incident]
        mask = sum(1 << i for i in indices)
        for i in indices:
            options[i].append((mask, t))

    def visit(left, chosen):
        if not left:
            yield tuple(chosen)
            return
        best = None
        for i, rows in enumerate(options):
            if left >> i & 1:
                valid = [row for row in rows if left & row[0] == row[0]]
                if not valid:
                    return
                if best is None or len(valid) < len(best):
                    best = valid
        for mask, t in best:
            yield from visit(left ^ mask, chosen + [t])

    yield from visit((1 << len(pairs)) - 1, [])


def main():
    data = json.loads(Path(__file__).with_name('steiner-six-cycle15-example.json').read_text())
    colors = [set(map(tuple, m)) for m in data['colors']]
    exterior = set()
    for a, b, c in combinations(range(15), 3):
        if (a,b) in colors[c] and (a,c) in colors[b] and (b,c) in colors[a]:
            exterior.update(((a,b), (a,c), (b,c)))
    residual = set(combinations(range(15), 2)) - exterior
    if len(residual) != 33:
        raise ValueError("expected 33 residual pairs")
    neighbors = [[v for v in range(15) if tuple(sorted((u,v))) in residual] for u in range(15)]
    local = [list(completions(neighbors, sum(1 << v for v in free))) for free in neighbors]
    # Precompute which candidate layouts contain each single- or double-block cut.
    rng = Random(15033)
    layouts = 1024
    all_layouts = (1 << layouts) - 1
    cut_layouts = {}
    block_maps = []
    for i in range(layouts):
        order = rng.sample(range(15), 15)
        block_maps.append({v: j // 3 for j, v in enumerate(order)})
        blocks = [sum(1 << v for v in order[j:j+3]) for j in range(0, 15, 3)]
        for cut in blocks + [a | b for a,b in combinations(blocks, 2)]:
            cut_layouts[cut] = cut_layouts.get(cut, 0) | (1 << i)

    @lru_cache(None)
    def successful(matching):
        failed = 0
        for cut in closed_sets(matching):
            failed |= cut_layouts.get(cut, 0)
        return all_layouts ^ failed

    checked = fallback = 0
    for lines in exterior_lines(exterior):
        fixed = [[] for _ in range(15)]
        for a,b,c in lines:
            fixed[c].append((a,b))
            fixed[b].append((a,c))
            fixed[a].append((b,c))
        candidates = [tuple(sorted(fixed[c] + list(m))) for c in range(15) for m in local[c]]
        common = all_layouts
        for m in candidates:
            common &= successful(m)
        if common:
            block_of = block_maps[(common & -common).bit_length() - 1]
        else:
            blocks, _ = find_blocks(candidates)
            block_of = {v: i for i, block in enumerate(blocks) for v in block}
            fallback += 1
        if not all(connected(m, block_of) for m in candidates):
            raise ArithmeticError("common witness failed direct connectivity check")
        checked += 1
    if checked != 6144:
        raise ValueError(f"unexpected number of exterior completions {checked}")
    print(f"{checked} exterior completions, each with a common witness for all residual redraws; "
          f"{fallback} exhaustive fallbacks")


if __name__ == '__main__':
    main()
