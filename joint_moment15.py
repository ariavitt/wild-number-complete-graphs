"""Verify the reduction to seven possible single-failure profiles on K15."""
from fractions import Fraction
from math import ceil
import sys

from third_moment15 import compute

REMOVED = {3, 5, 6, 7, 11, 12, 13}
PRICES = (0, 35082, 1877, 54, 3310, 556, 35150, 1008, 39306, 3862, 37402)


def main():
    mass, rows = compute(sys.argv[1], REMOVED, 'joint-moment-weights.txt', PRICES)
    if mass != 43960 or [row[0] for row in rows] != list(range(11)):
        raise ArithmeticError('incorrect profile mass or pair classification')
    print('pair type | joint failures | selected failures | adjusted score bound')
    for row in rows:
        print(*row)
    minimum = min(140*b + 168*r - upper for _, b, r, upper in rows)
    bound = Fraction(112*1401400 - 70*15*191800, 42) - 15*mass + Fraction(minimum, 2)
    if bound != Fraction(72205, 6):
        raise ArithmeticError('unexpected lower bound')
    print('Private partitions outside the seven removed profiles, if no full witness:', ceil(bound))


if __name__ == '__main__':
    main()
