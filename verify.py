"""Replay the archived UNSAT proof for A13(0), light-star cube 364."""
import gzip
import hashlib
import itertools
from pathlib import Path
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parent
CASE = ROOT / "cube-364"
FORMULA_SHA256 = "61098e6ec80e6d28fe6d05f1a66fe4d6c845e03635e31c657bd4bbdc1442d29d"
STAR = {0: 1, 1: 7, 2: 9, 3: 10, 4: 5, 5: 11, 7: 0, 8: 4}


def check_formula(formula):
    data = formula.read_bytes()
    if hashlib.sha256(data).hexdigest() != FORMULA_SHA256:
        raise ValueError("unexpected input formula")
    # Decode the last eight unit clauses using gen13's edge-major numbering.
    pairs = [(edge, color) for edge in itertools.combinations(range(9), 2)
             for color in range(13) if color not in edge]
    units = [list(map(int, line.split())) for line in data.splitlines()[-8:]]
    expected = {(tuple(sorted((6, vertex))), color) for vertex, color in STAR.items()}
    if any(len(row) != 2 or row[1] != 0 or not 1 <= row[0] <= len(pairs) for row in units):
        raise ValueError("invalid star clauses")
    if {pairs[lit-1] for lit, _ in units} != expected:
        raise ValueError("star does not match cube 364")


def main():
    formula = CASE / "formula.cnf"
    check_formula(formula)
    with tempfile.TemporaryDirectory() as tmp:
        checker = Path(tmp) / "drat-trim"
        proof = Path(tmp) / "proof.drat"
        with gzip.open(CASE / "proof.drat.gz", "rb") as compressed, proof.open("wb") as out:
            shutil.copyfileobj(compressed, out)
        subprocess.run(["cc", "-O2", str(ROOT / "checker" / "drat-trim.c"),
                        "-o", str(checker)], check=True)
        run = subprocess.run([str(checker), str(formula), str(proof)], check=True,
                             stdout=subprocess.PIPE, text=True)
        if "s VERIFIED" not in run.stdout.splitlines():
            raise RuntimeError(run.stdout)
        print(run.stdout.strip())
        print("A13(0), light vertex 6, cube 364: UNSAT proof verified")


if __name__ == "__main__":
    main()
