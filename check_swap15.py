"""Certify a one-swap repair for the seven profiles in the cyclic K15 archive."""
import json
import subprocess
import sys

from construct15 import validate
from joint_moment15 import REMOVED
from nine_points import closed_sets
from third_moment15 import ROOT, profile_keys


def encode(colors, target):
    validate(colors)
    partners = []
    closed = {}
    for c, matching in enumerate(colors):
        row = [15] * 16
        for u, v in matching:
            row[u], row[v] = v, u
        row[15] = row.index(15)
        partners.extend(row)
        for cut in closed_sets(matching):
            if bin(cut).count('1') in (3, 6):
                closed[cut] = closed.get(cut, 0) | (1 << c)
    return [target, len(closed), *partners, *(v for item in closed.items() for v in item)]


def main():
    _, keys = profile_keys(set(range(14)) - REMOVED)
    data = [len(keys), *sorted(keys)]
    archive = json.loads((ROOT / 'k15-witnesses.json').read_text())
    for row in archive:
        colors = [[((u+c) % 15, (v+c) % 15) for u,v in row['base']] for c in range(15)]
        data.extend(encode(colors, 1))
    example = json.loads((ROOT / 'mixed15-example.json').read_text())['colors']
    data.extend(encode(example, (1 << 15) - 1))
    output = subprocess.check_output([sys.argv[1]], input=' '.join(map(str, data)), text=True)
    counts = [tuple(map(int, line.split())) for line in output.splitlines()]
    if len(counts) != 88 or any(good <= 0 or eligible != repaired
                                for good, eligible, repaired in counts):
        raise ArithmeticError('missing one-swap repair or incomplete archive')
    print('Cyclic representatives:', len(archive),
          'eligible and repaired:', 15 * sum(n for _, n, _ in counts[:-1]))
    print('Mixed example, full / eligible / repaired:', *counts[-1])


if __name__ == '__main__':
    main()
