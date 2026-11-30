"""Generate the six-cycle residual representatives for nineteen singly closed triples."""
import argparse
import hashlib
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory


def least_image(mask):
    marked = [v for v in range(6) if mask & (1 << v)]
    return min(sum(1 << ((shift + sign*v) % 6) for v in marked)
               for shift in range(6) for sign in (1, -1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('generator', type=Path, help='compiled sixcycle16 executable')
    parser.add_argument('output', type=Path)
    parser.add_argument('--jobs', type=int, default=1, help='concurrent wedge searches')
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('--jobs must be positive')
    masks = sorted({least_image(mask) for mask in range(64)})
    expected = {0: 0, 1: 1594, 3: 29392, 5: 42403, 7: 130547, 9: 22940,
                11: 440848, 15: 527686, 21: 165352, 23: 947216, 27: 556074,
                31: 2035173, 63: 871916}
    if masks != sorted(expected):
        raise ArithmeticError('unexpected dihedral orbits')

    with TemporaryDirectory(dir=args.output.parent) as tmp:
        def generate(mask):
            path = Path(tmp) / f'mask-{mask}.txt'
            subprocess.run([args.generator.resolve(), path, '19', '--wedges', str(mask)], check=True)
            with path.open('rb') as rows:
                if sum(1 for _ in rows) != expected[mask]:
                    raise ArithmeticError(f'unexpected graph count for mask {mask}')
            return path

        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            files = list(pool.map(generate, masks))
        merged = Path(tmp) / 'union.txt'
        with merged.open('wb') as output:
            subprocess.run(['sort', '-u', *files], env={**os.environ, 'LC_ALL': 'C'},
                           stdout=output, check=True)
        digest = hashlib.sha256()
        count = 0
        with merged.open('rb') as rows:
            for row in rows:
                count += 1
                digest.update(row)
        if count != 3573886 or digest.hexdigest() != '851249613b2bba3352ea611f1457bc568fb64e8716034df49c4568f361aca8cd':
            raise ArithmeticError('unexpected six-cycle representative list')
        os.replace(merged, args.output)
        print(f'{count} distinct six-cycle residual graphs at nineteen singles')


if __name__ == '__main__':
    main()
