"""Integer verification of the degree bounds in proof-k13-k14.md (stdlib only)."""
from functools import lru_cache


def local_rows(k, heavy, special):
    heavy_count = 6 - k
    light_count = 9 - heavy_count
    for a in range(light_count - int(not heavy) + 1):
        for c in range(4 - k + 1):
            ordinary_heavy = 8 - a - c - int(k == 1 and not special)
            if 0 <= ordinary_heavy <= heavy_count - int(heavy):
                size = 3 if heavy else 2
                offset = 10 if k == 0 else 9 + 3 * special
                yield a, c, size + offset + a - c


def check(k, exceptional, intercepts, beta, penalty, claimed_bound):
    h = 6 - k
    types = [(i < h, i == exceptional) for i in range(9)]
    rows = [list(local_rows(k, *kind)) for kind in types]
    for kind, choices in zip(types, rows):
        for a, c, m in choices:
            if m < 8 or m*m > intercepts[kind] + 21*a - beta*c + penalty*(a == 4):
                raise ValueError(f"invalid local inequality at {kind}, {a}, {c}")

    # Second route: maximize the square sum directly over all allowed row profiles.
    @lru_cache(None)
    def maximum(i, light, ordinary, fours_left):
        if i == 9:
            return 0 if light == ordinary == 0 else None
        best = None
        for a, c, m in rows[i]:
            if a > light or c > ordinary or (a == 4 and fours_left == 0):
                continue
            tail = maximum(i+1, light-a, ordinary-c, fours_left-int(a == 4))
            if tail is not None:
                value = m*m + tail
                best = value if best is None else max(best, value)
        return best

    peak = maximum(0, 4*(9-h), 6*(4-k), 2)
    if peak is None or peak > claimed_bound:
        raise ValueError(f"degree-square maximum {peak}, claimed bound {claimed_bound}")
    total = 34+k
    margins = []
    for b in range(28, total+1):
        removed = total-b
        degree_bound = claimed_bound - 3*removed*(16-removed)
        margins.append(19*b*b - 868*b + 23520 - 12*degree_bound)
    if min(margins) <= 0:
        raise ValueError("degree-square inequality does not rule out a blocker")
    print(f"k={k}, special vertex={exceptional}, exact profile maximum={peak}, "
          f"minimum scaled margin={min(margins)}")


if __name__ == "__main__":
    light, heavy = (False, False), (True, False)
    check(0, None, {light:176, heavy:193}, 28, 0, 1266)
    check(1, 0, {light:145, heavy:162, (True, True):267}, 27, 10, 1363)
    check(1, 8, {light:151, heavy:168, (False, True):226}, 29, 4, 1341)
