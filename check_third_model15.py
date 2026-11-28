"""Compare all one-, two- and three-color joint failures with a zero-free model."""
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from construct15 import validate
from first_triple import partitions
from nine_points import closed_sets

ROOT = Path(__file__).resolve().parent
FULL = (1 << 15) - 1


def main():
    model = json.loads((ROOT / 'third-moment-model.json').read_text())
    archive = json.loads((ROOT / 'k15-witnesses.json').read_text())
    base = archive[model['base_index']]['base']
    colors = [[((a+i) % 15, (b+i) % 15) for a,b in base] for i in range(15)]
    validate(colors)
    closed = [0] * (FULL + 1)
    for i, color in enumerate(colors):
        for cut in closed_sets(color):
            closed[cut] |= 1 << i
    counts = [0] * (FULL + 1)
    for blocks in partitions(tuple(range(15))):
        failures = 0
        for i, a in enumerate(blocks):
            failures |= closed[a]
            for j in range(i):
                failures |= closed[a | blocks[j]]
        counts[failures] += 1
    full_witnesses = counts[0]
    # For each subset obtain the number of supersets with multiplicity.
    for i in range(15):
        bit = 1 << i
        for mask in range(FULL + 1):
            if not mask & bit:
                counts[mask] += counts[mask | bit]

    synthetic = {}
    for mask, num, den in model['weights']:
        if not 0 < mask <= FULL or min(num, den) <= 0:
            raise ValueError('invalid support or mass')
        weight = Fraction(num, den)
        start = mask
        while True:
            if mask in synthetic:
                raise ValueError('overlapping orbits')
            synthetic[mask] = weight
            mask = ((mask << 1) & FULL) | (mask >> 14)
            if mask == start:
                break
    checked = 0
    for size in range(4):
        for group in combinations(range(15), size):
            term = sum(1 << j for j in group)
            mass = sum(w for mask, w in synthetic.items() if mask & term == term)
            if mass != counts[term]:
                raise ArithmeticError('joint failure mass differs')
            checked += 1
    if checked != 576 or counts[0] != 1401400 or full_witnesses != 103452:
        raise ArithmeticError('partition or event total mismatch')
    print(f'{checked} masses agree; full witnesses: graph {full_witnesses}, model 0')


if __name__ == '__main__':
    main()
