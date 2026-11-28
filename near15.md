# Ten edges for fourteen colors out of fifteen

**Proposition.** In any minimum proper coloring of K₁₅ there are at least 31192 partitions into five triples for which ten tree edges inside the triples give a connected graph with each of at least 14 colors. The same is true for K₁₆ after removing any predefined vertex and returning it to the graph. The symmetry of the coloring is arbitrary.

## Counting for a pair of colors

We take an equally probable unordered partition of 15 vertices into five triples. Total N = 15! / ((3!)⁵ · 5!) = 1401400 partitions. Let X be the number of colors with which five trees produce a disconnected graph. After contracting the trees, the graph has five vertices. Disconnection is equivalent to having a closed triple or a closed union of two triples, since the smaller side of a cut has at most two blocks. Closedness in color means that none of its edges comes out of the set.

Let's complete each color to a perfect matching on 16 vertices by connecting the new vertex with the missing one. The two colors form a set of alternating even cycles of length at least four. To count joint failures, it is enough to know the lengths of the cycles and the cycle length of the marked new vertex. Indeed, cycles of equal length can be rearranged, and when displaying a marked cycle, you can choose a direction that matches the colors on the first edge. Then we delete the marked vertex.

For one color, the number of failures is 191800. The table shows the number of splits that failed for both colors. Columns with multiple values correspond to each other from left to right.

| Cycle lengths | Marked cycle length | Joint failures |
| --- | --- | --- |
| 16 | 16 | 23 488 |
| 12, 4 | 4, 12 | 33 772, 23 772 |
| 10, 6 | 6, 10 | 23 660, 24 832 |
| 8, 8 | 8 | 23 456 |
| 8, 4, 4 | 4, 8 | 34 048, 24 024 |
| 6, 6, 4 | 4, 6 | 36 748, 25 288 |
| 4, 4, 4, 4 | 4 | 34 600 |

This is a finite enumeration of all types: after dividing the lengths by two, we get all partitions of eight into parts of size at least two. The test selects two partners for the smallest remaining vertex, repeats the selection, and tests all one- and two-block cuts. This rule visits each partition exactly once. When checking cuts, the edge to the deleted vertex is skipped. [Brute force code](near15.cpp)

## Bound for all fifteen colors

When summing over all partitions, we obtain ΣX = 15 191800. The sum ΣX(X−1) takes into account ordered pairs of different colors, whence ΣX(X−1) ≥ 15 14 23456. Consequently,

    Σ (X−2)(X−15) ≥ 210 · 23 456 − 16 · 15 · 191 800 + 30N = 935 760.

For 2 ≤ X ≤ 15 the term is non-positive. For X = 0 it is 30, for X = 1 it is 14. Therefore, for the partition numbers N₀ and N₁ with the corresponding values of X we have 30N₀ + 14N₁ ≥ 935760. This gives N₀ + N₁ ≥ 31192. If the coloring does not admit a complete witness at all, it has **at least 66840 splits with a single unsuccessful color**. For K₁₆, each color has one edge connecting the returned vertex to the others, which preserves the connectivity of each of the successful colors.

## Why pairwise probabilities are not enough

Consider a coloring of K₁₆ on binary vectors of length 4: for each non-zero c, connect x with x+c. Any two colors form four 4-cycles (cosets of the plane they generate). After removing zero, the one-color and two-color probabilities of failure in this coloring are 191800/N and 34600/N, respectively, for each color and each pair.

The following abstract pattern has the same meanings for each color and each pair. Let us choose the size of the set of unsuccessful colors to be 1, 2 or 8 with probabilities of 2711/7007, 1621/3003 and 1541/21021, respectively. With a fixed size, we select a subset of colors evenly. Direct substitution gives E[X] = 2055/1001 and E[X(X−1)] = 5190/1001. Dividing by 15 and 210 gives exactly the stated probabilities. There is always a bad color in a model. Therefore, the conclusion N₀ > 0 for all colorings requires additional information about the events. This probabilistic model is not a graph counterexample.

## Exact search for a counterexample

For K₁₅, a complete witness of ten edges must be a forest on five triples. Indeed, a singleton component remains isolated after adding the color that misses its vertex. The size two component remains isolated after adding the color of its inner edge. Therefore, all components have at least three vertices. Ten edges leave at least five components, from which there are exactly five components of three vertices and two edges. Thus, the exhaustion of partitions into five triples solves the problem for one fixed coloring.

In the search program, the variable x(u,v,c) resolves the color c for edge uv, where c is different from u and v. Each edge requires at least one color, and each color can have at most one incident edge at each vertex. The total capacity is 15 · 7 = 105 ribs, which is equal to the number of ribs K₁₅. Therefore, each edge receives exactly one color. Numbering simultaneously denotes missing vertices. The fixed color 0 can be brought to the matching specified in the code by rearranging the remaining vertices.

The search takes the SAT model, finds successful partitions in it, and adds to each one the requirement that one of its 15 cuts be closed by some color. If closure is declared, all vertices of the cut except the missing one must have a partner of a given color inside it. There are enough implications in this direction: a real counterexample satisfies the restrictions by marking truly closed cuts. When a quick witness search finds nothing, the program exhausts all partitions for the current coloring. The unsatisfiability of even an intermediate formula would be sufficient for general proof after independent verification of the certificate. Reaching the computing limit leaves the question open.

To reproduce the table, standard C++17 is sufficient. A separate exploratory search uses the python-sat package and can store an intermediate DIMACS formula.

```sh
c++ -O3 -std=c++17 near15.cpp -o /tmp/wild-near15
/tmp/wild-near15
python3 -m venv /tmp/wild-solver
/tmp/wild-solver/bin/pip install python-sat
/tmp/wild-solver/bin/python search_counterexample15.py --cnf /tmp/wild-k15.cnf
```

[Search code](search_counterexample15.py)

## Twelve cases to search

Subsequent evaluation takes into account the combined failures of the three colors and reduces the sufficient list to nine types. Below is the original count for two colors. [Gain and its verification](third-moment15.md)

In a hypothetical counterexample, let's choose a partition with a single bad color. When triples are contracted, seven edges of this color form a disconnected multigraph on five vertices. The block containing the missing point has degree two, the rest have degree three. The loop is counted twice. This multigraph with a marked block determines the "partition, color" pair up to renaming. Indeed, block isomorphism is lifted by matching the ends of the corresponding edges and two missing points.

The program lists edge multiplicities for given degrees and identifies the results when rearranging four unmarked blocks. This results in 14 types. For fixed blocks and a missing vertex, the number of matchings with multiplicity matrix m is 2! · (3!)⁴ / (∏ mᵢⱼ! · ∏ 2^mᵢᵢ), where the first product is taken at i ≤ j. The numerator assigns edge ends to block vertices. The denominator takes into account rearrangements of parallel edges and reversals of loops. We add the values from matrices of each type, numbering the blocks once. To get to the number of splits for a fixed color, we multiply by N / 135135 by double counting: with a fixed missing vertex, there are 13!! = 135135 equal matchings.

Types 6 and 13 correspond to 1120 and 2520 partitions per color. For all colors there are no more than 15 · (1120 + 2520) = 54600 such splits with a single failure. Of the required 66840, at least **12240** remain with types outside this pair. To exclude counterexamples, it is enough to exclude types 0–5 and 7–12. They describe the possible choice of partitioning within a coloring, so that one coloring can appear in several cases. [Enumeration of types](near_profiles15.py)

The parameter `--profile i` fixes a representative of type i for color 0 and requires that the remaining colors intersect all 15 cuts of this partition. For each of the 12 types, a separate run with `--conflicts 12000` returned UNKNOWN. Running without type restrictions with `--conflicts 1000000` tested three models, added restrictions for 185 partitions, and also returned UNKNOWN (python-sat 1.9.dev25, Minisat22). None of the 12 cases have yet been ruled out.

For K₁₆, a witness of ten edges has at least six components. A size two component is not possible, and two one-point components remain isolated together after adding the color of the edge connecting them. Therefore, six components require at least 1 + 5 · 3 = 16 vertices, with equality forcing one single-point component and five triples. Removing a single-point vertex preserves connectivity with each color: it has degree one in the merged graph. This means that for a particular coloring K₁₆ a complete witness is necessary and sufficient for at least one of the 16 deletions. The counterexample for one removal would not by itself disprove the statement for K₁₆.
