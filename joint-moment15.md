# Seven types to find a counterexample on K₁₅

Let N₀ be the number of splits into five triples that are successful for all 15 colors at once. Let G be the number of partitions with a single unsuccessful color for which contraction of triples gives one of the types **0, 1, 2, 4, 8, 9, 10**. The numbering coincides with the profile archive. For each minimum proper coloring of K₁₅ we obtain the inequality

    16N₀ + 6G ≥ 72 205.

In particular, for N₀ = 0 there are at least **12,035** partitions of these seven types. To exclude counterexamples, it is sufficient to exclude colorings that allow such a choice of partition and do not have a complete witness. An arbitrary coloring can fall into several cases at once. [Definition and numbering of types](near_profiles15.py) · [Previous reduction to nine types](third-moment15.md)

## Joint bound

Let us keep the notation of the previous proof. N = 1401400 and ΣX = 15 191800, where X is the number of unsuccessful colors, and the sum is taken over all partitions. Now D = {3,5,6,7,11,12,13}. The number of marked failures with a type from D is equal to T = 15 43960. For an ordered pair of colors a,b, let B and R denote, respectively, the number of their joint failures and the number of such failures with type a from D. For the third color c, let s and r denote the same numbers with the additional condition of failure c.

The polynomial (2−X)(X−7)(X−8) is equal to 112 for X = 0, equal to 42 for X = 1, and non-positive for the remaining possible X. For the noted failure, set Z = X−1. From 20 1[Z≥1] ≥ 8Z−Z(Z−1) follows an upper bound on the number of unique failures belonging to D. Subtracting it from the estimate of the first polynomial, we obtain

    (112/42)N₀ + G ≥ (112N−70ΣX)/42 − T
        + (1/420) Σ_(a,b) [140B + 168R − Σ_c (10s + 21r)].

Here a, b, c are pairwise distinct. The numbers s and r for each candidate c are calculated by exact counting of closed cuts. [Derivation of two initial inequalities and formulas for s and r](third-moment15.md)

We assign an integer correction p to each of the 11 pair types. Let us add to 10s+21r the expression 2p(a,b)−p(a,c)−p(b,c). For each unordered triple, the sum of the corrections over its six orders is zero: each of the three pairs receives a coefficient of 2 twice and a coefficient of −1 four times. Therefore, the global inequality is preserved, and the upper bound for the internal sum can be selected separately for each type of pair.

For fixed a,b, we set L(c) = 10s + 21r + 2p(a,b) − p(a,c) − p(b,c). In K₁₆, each of the 13 remaining missing points v occurs in exactly one of the remaining colors. Let us write hᵥ = max(8L(c) − Σ_{e∈c} w(e)) over all perfect matchings outside a,b, pairing v with the added vertex. Each edge outside a,b in the complete coloring is used exactly once. Therefore Σ_c L(c) does not exceed

    U = floor[(Σ_{e outside a,b} w(e) + Σᵥ hᵥ)/8].

Maxima are taken with a sign. The selection of coefficients used linear programming. The checker exhausts all valid matchings and uses integer arithmetic. It also checks the classification of all members of the pairs against the order of the table. [Edge coefficients](joint-moment-weights.txt) · [Check](joint_moment15.py)

| Cycles | Marked cycle | p | B | R | U |
|---|---:|---:|---:|---:|---:|
| 16 | 16 | 0 | 23488 | 5040 | 676298 |
| 12,4 | 4 | 35082 | 33772 | 7432 | 1963835 |
| 12,4 | 12 | 1877 | 23772 | 5216 | 719692 |
| 10,6 | 6 | 54 | 23660 | 4840 | 666785 |
| 10,6 | 10 | 3310 | 24832 | 5596 | 852997 |
| 8,8 | 8 | 556 | 23456 | 5032 | 666775 |
| 8,4,4 | 4 | 35150 | 34048 | 7640 | 1913716 |
| 8,4,4 | 8 | 1008 | 24024 | 5384 | 685336 |
| 6,6,4 | 4 | 39306 | 36748 | 8464 | 2286428 |
| 6,6,4 | 6 | 3862 | 25288 | 5572 | 878514 |
| 4,4,4,4 | 4 | 37402 | 34600 | 8056 | 1985364 |

The minimum of 140B + 168R − U is 3458735. Substitution for all 210 ordered pairs gives the right-hand side 72205/6 and proves the stated inequality. The general case N₀ > 0 remains open in the project.

## Is it possible to fix a single failure by exchanging vertices?

One exchange selects two blocks and swaps one vertex from each. There are 10 · 3 · 3 = 90 options. For each of the 87 representatives of cyclic colorings K₁₅, such an exchange leads to a complete success from **any** partition of the seven specified types with a single failure. In total, by representatives this is 23611755 partitions. When checking, it is enough to fix the unsuccessful color and multiply the number of partitions by 15: the cyclic shift acts transitively on colors. For the attached example with two mixed colors without such reduction, 119,326 complete witnesses and 268,189 suitable splits with a single failure were obtained. For each of the latter, an exchange was also found. [Searching for exchanges](swap15.cpp) · [Playback](check_swap15.py)

**For an arbitrary coloring, this rule is false in all seven types.** For each type, a separate explicit coloring is found and an initial partition is indicated where exactly one color fails. All 90 exchanges leave at least one unsuccessful color, and the recorded sequence of two exchanges provides a complete witness. An independent check constructs ten tree edges and traverses the union with each of the 15 colors. These examples exclude universal fixing with one exchange from a preselected partition. The possibility of choosing a different initial partition in the same coloring remains. [Seven examples and exchanges](one-swap-obstructions.json) · [Connectivity check](check_stuck15.py)

Finding a SAT with a pinned profile now immediately requires all adjacent splits that succeed for color 0 to fail. These restrictions are necessary for the counterexample. Open cuts of the original partition can be skipped when writing adjacent constraints. [Search code](search_counterexample15.py)

All of the above checks are included in `./check_all.sh`. For a separate numerical bound check:

```sh
c++ -O3 -std=c++17 near15.cpp -o /tmp/wild-near15
python3 joint_moment15.py /tmp/wild-near15
```
