# Nine cases to find a counterexample on K₁₅

For any minimum proper coloring of K₁₅, at least **89,440** partitions into five triples give a connection with 14 or 15 colors. If there is no complete witness, at least **235317** partitions give a connection with exactly 14 colors. For at least **25622** of them, the only unsuccessful color is one of the types **0, 1, 2, 4, 5, 8, 9, 10, 11**. Therefore, to disprove the existence of a counterexample, it is sufficient to exclude these nine cases. The general reachability of all 15 colors remains open in the project. [Definitions of types and criterion of five triples](near15.md)

## What quantities are calculated

Let X be the number of unsuccessful colors in the split, N = 1401400 be the number of splits. All sums below are taken by partitions without normalization. From the previous calculation ΣX = 15 191800. For a fixed **ordered** pair of colors a,b, the program calculates four integers:

- B is the number of splits that failed for both colors;
- U is the upper limit of the sum over the remaining 13 colors c of the numbers of partitions that were unsuccessful for a, b, c;
- R - the same count as B, with the condition that the type of color a belongs to the set D = {3,6,7,12,13};
- V is an upper bound similar to U, with the same condition on a.

For the two marked colors, 11 types are possible: they are specified by the lengths of alternating cycles after adding a vertex and the length of the cycle of this vertex. The table is reproduced in its entirety. In each type, color a is the first color of the constructed representative.

| Cycles | Marked | B | U | R | V |
|---|---:|---:|---:|---:|---:|
| 16 | 16 | 23488 | 69678 | 2216 | 8511 |
| 12,4 | 4 | 33772 | 100884 | 3412 | 10852 |
| 12,4 | 12 | 23772 | 66937 | 2444 | 8534 |
| 10,6 | 6 | 23660 | 72590 | 2060 | 7251 |
| 10,6 | 10 | 24832 | 72511 | 2560 | 13240 |
| 8,8 | 8 | 23456 | 68353 | 2240 | 8230 |
| 8,4,4 | 4 | 34048 | 98112 | 3600 | 10832 |
| 8,4,4 | 8 | 24024 | 65234 | 2696 | 8277 |
| 6,6,4 | 4 | 36748 | 106068 | 4132 | 18616 |
| 6,6,4 | 6 | 25288 | 71748 | 2632 | 12691 |
| 4,4,4,4 | 4 | 34600 | 96240 | 3976 | 11368 |

## How to check the third color

Let us list all partitions that fail for a and b. For each, we write down the frequencies of all blocks and combinations of two blocks. We also write down the frequencies of the co-occurrence of block T and a disjoint pair of blocks with the union S. The second set of frequencies uses only partitions where a is of type D.

Let's look at every perfect matching c that does not use edges a,b in K₁₆. After removing the marked vertex, c has a missing point and seven edges. A closed triple consists of this point and one edge; closed six - made of three edges. The sum of the corresponding frequencies counts the failures with multiples. In one partition, exactly 0, 1 or 3 closed cuts out of the fifteen considered are possible:

- Two closed triples are impossible: both would contain a missing point.
- Two different closed unions of block pairs cannot intersect on the same block. The intersection would be a closed triple, although both six-sets are entirely covered in pairs and do not contain the missing point. Two disjoint closed six-sets leave a closed triple.
- With a closed triple and a closed six, they do not intersect, and the remaining six is also closed.

Therefore, from the sum of frequencies we subtract two units for each partition with three closed cuts. To do this, we select one edge per triple and divide the remaining six edges into two groups of three without taking into account the order. We get the exact number s(c) of failures for three colors, and from the second set of frequencies we get the exact number r(c) with a type constraint. For one c of each pair type, the program independently checks both numbers against direct cut testing. [Counting](third_moment15.hpp) · [Direct check](near15.cpp)

For V, we add up the maximum r(c) for each of the 13 possible missing points: in the complete coloring such a point occurs exactly once. For U we use integer weights w(e) of the edges K₁₆. By exhaustive search we calculate h = max(0, max_c (8s(c) − Σ_{e∈c} w(e))). The remaining 13 colors cover each edge outside a,b exactly once. Therefore, U can be taken to be equal to the integer part of (Σ_{e outside a,b} w(e) + 13h) / 8. The selection of the weights used linear programming, and the testing of each inequality and totals uses only integers and rational fractions. [Weights in lexicographic order of edges](third-moment-weights.txt)

## Cubic inequality

Let Fₖ(x) = (2−x)(x−k)(x−k−1). For integer x ≥ 2 and integer k ≥ 2, we have Fₖ(x) ≤ 0. For x = 0, the value is 2k(k+1), for x = 1, k(k−1). Expansion into decreasing factorials gives

    Σ Fₖ(X) ≥ 2k(k+1)N − k(k+3)ΣX + Σ_(a,b) (2kB − U).

Indeed, ΣX(X−1) = Σ B, and ΣX(X−1)(X−2) ≤ Σ U. For k = 8, we replace each of the 210 terms with the minimum from the table and divide by 144. Rounding up gives 89,440. In the absence of a complete witness, dividing a similar estimate for k = 7 by 42 gives 235317.

## How to exclude five types from required searches

Consider the marked failures (partition, color a of type from D). There are a total of T = 15 · 20440 = 306600 by counting profiles. Let Z = X−1 for each marked failure. The first sum Σ Z is equal to the sum R over pairs, the second sum Σ Z(Z−1) does not exceed the sum V. For an integer z ≥ 0

    1[z ≥ 1] ≥ (8z − z(z−1)) / 20.

For z ≥ 1, the difference is (z−4)(z−5)/20. Thus, the noted failures with Z = 0 are no more than T − Σ_(a,b)(8R−V)/20. In the absence of a complete witness, we subtract this estimate from the lower bound Σ F₇(X)/42 for the number of partitions with X = 1. The number of partitions with a single failure outside D is then at least

    (112N − 70ΣX)/42 − T + 210 · min[(14B−U)/42 + (8R−V)/20].

The minimum is taken in one line for all four coefficients at once. The right-hand side is 153727/6, which after rounding up gives 25622. The cases can overlap in colorings: the statement guarantees that a partition outside D will be chosen in every putative counterexample.

Checking numbers from the repository root:

```sh
c++ -O3 -std=c++17 near15.cpp -o /tmp/wild-near15
python3 third_moment15.py /tmp/wild-near15
```

## What exact three-color probabilities can establish

Let's take the last cyclic representative in the archive (index 86 when numbered from scratch). An exhaustive count gives exactly 103452 splits that are successful for all colors. For comparison, let us construct another probability distribution on the sets of unsuccessful colors. Its support consists only of **non-empty** sets. Moreover, for each of the 15 colors, each of the 105 pairs and each of the 455 triples, the probability of their joint failure coincides with the probability of this particular coloring.

The certificate contains 40 orbits under the cyclic shift of color marks. Each entry specifies a bitmask and a positive rational weight for **each distinct set** in its orbit. To obtain the probabilities, all weights are divided by 1401400. The test enumerates the graph partitions and independently sums the weights of the synthetic distribution. For all 575 non-empty sets up to size three, as well as for the total mass, the equalities are checked exactly.

Thus, even a complete table of probabilities of joint failures up to the third order admits a distribution with a zero probability of complete success where there is a positive probability in the graph. For a general proof using this table, additional restrictions will be needed, for example on the realizability of the distribution by partitions of the graph. The synthetic distribution does not provide a counterexample coloring. [Certificate](third-moment-model.json) · [Independent verification](check_third_model15.py)
