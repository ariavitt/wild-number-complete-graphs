"""Verify the cubic bound and count private partitions outside five profiles."""
from fractions import Fraction
from itertools import permutations
from math import ceil, factorial
from pathlib import Path
import subprocess
import sys

from near_profiles15 import CELLS, profiles

ROOT = Path(__file__).resolve().parent
REMOVED = {3, 6, 7, 12, 13}


def profile_keys(removed):
    sizes = profiles()
    keys = set()
    mass = 0
    for i, (profile, size) in enumerate(sizes.items()):
        if i not in removed:
            continue
        mass += size
        for p in permutations(range(5)):
            key = sum(n << (2 * CELLS.index(tuple(sorted((p[a], p[b])))))
                      for (a, b), n in zip(CELLS, profile))
            keys.add(key)
    return mass, keys


def compute(checker, removed=REMOVED, weights="third-moment-weights.txt", prices=()):
    mass, keys = profile_keys(removed)
    data = ' '.join(map(str, [len(keys)] + sorted(keys)))
    if prices:
        data += '\n' + ' '.join(map(str, prices))
    data += '\n' + (ROOT / weights).read_text()
    result = subprocess.run([checker, '--joint-moment' if prices else '--third-moment'], input=data, text=True,
                            capture_output=True, check=True)
    rows = [tuple(map(int, line.split())) for line in result.stdout.splitlines()]
    if len(rows) != 11 or any(len(row) != 4 for row in rows):
        raise ArithmeticError('expected eleven marked pair types')
    return mass, rows


def main():
    mass, rows = compute(sys.argv[1])
    n = factorial(15) // (6**5 * factorial(5))
    first = 15 * 191800

    def cubic(k):
        return (2*k*(k+1)*n - k*(k+3)*first
                + 210 * min(2*k*b-u for b,u,_,_ in rows))

    near = ceil(Fraction(cubic(8), 2*8*9))
    private = ceil(Fraction(cubic(7), 7*6))
    constant = Fraction(2*7*8*n - 7*10*first, 7*6) - 15*mass
    per_pair = [Fraction(14*b-u, 42) + Fraction(8*r-v, 20) for b,u,r,v in rows]
    outside = ceil(constant + 210*min(per_pair))
    print('pair failures | third-color upper bound | selected pair failures | selected upper bound')
    for row in rows:
        print(*row)
    print('At most one failure:', near)
    print('Private partitions if no full witness:', private)
    print('Private partitions outside profiles', sorted(REMOVED), ':', outside)
    if (mass, near, private, outside) != (20440, 89440, 235317, 25622):
        raise ArithmeticError('moment certificate mismatch')


if __name__ == '__main__':
    main()
