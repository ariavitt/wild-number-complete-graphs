# Ten common edges when partitioning 7+8

**Assertion.** Let the minimum proper coloring of K₁₅ have the vertices divided into parts A and B of sizes 7 and 8. Let each color either have all the edges inside the parts, or have all the edges between the parts. Then the minimum of common edges is 10. This is also true on K₁₆ with the same condition for the 8+8 partition. By common edges we mean one set that gives a connected graph when combined with any one color class. The lower bound follows from Theorem 3.4 of the original paper. The upper one is proved below by calculation, which does not require computer enumeration of colorings. Status: manuscript without external review. [Original article](https://arxiv.org/html/2610.22142v1)

## Choosing the first triple

On K₁₅, each color occupies seven edges. Exactly eight colors cover the 56 edges between the parts. The remaining seven have three edges in A and four in B. Internal colors pass through different vertices of A. Transverse colors pass through different vertices of B. By adding a vertex ∞ to A, we extend each crossing color to a bijection f from A∪{∞} to B. For a fixed argument vertex, its eight images in eight colors are different.

Let us fix a in A. For a pair Y in B, take the triple H={a}∪Y. Let us call a set closed in color if no edge of this color crosses its cut. Let us exclude Y for which H is closed. For an internal color, this is possible only for the color c₀, which missed a, and four pairs of its matching in B. For a crossing color, exactly the pair {f(a),f(∞)} is prohibited. This means that for each a at least 28−4−8=16 pairs of Y are allowed.

## Nine possible assignments

Let H be admissible. Let's split A∖{a} into three unordered pairs P₁,P₂,P₃ (15 ways). Let's choose three vertices J from B∖Y (20 ways) and denote the remaining triple in B by S. The bijection between three pairs P and three vertices j from J defines five blocks: H, S and three blocks P∪{j}. A successful partition yields ten edges if we select two tree edges within each triple.

You need to check five single blocks and ten unions of two blocks, since the additions define the same cuts. Closure within the parts requires an even number of vertices B. For a crossing color, the number of vertices B of a closed set either coincides with the number of vertices A or is greater than it by one. By these two rules S, all P∪{j} and H∪S are automatically admissible. H checked when selecting. The remaining options are listed in the table. Here Q=J∖{j}.

| When the correspondence P ↔ j is excluded | Possible color |
|---|---|
| S∪P∪{j} is closed | Internal, rib colors P |
| ((A∖{a})∖P)∪Q closed | Internal, Q fin colors |
| H∪P∪{j} is closed | Transverse, with f({a}∪P)=Y∪{j} |

The second line describes the union of two **other** paired blocks, so it only depends on one match. A target bijection exists if its three cells remain allowed.

## Counting forbidden cells

We uniformly select one of 300 combinations of partitioning into pairs and sets J, then one of nine cells. The resulting P is uniform among 15 pairs from A∖{a}; regardless of it, Q is uniform among the 15 pairs from B∖Y, and j is uniform among the six vertices of B∖Y. The independence of Q and j from each other is not required.

1. Let d be the color of edge Y. By the admissibility of H we have d≠c₀. For the first row, with color P equal to d, three edges of this color remain inside B∖Y. With a different color, two remain. The quadruple S∪{j} is equal to the complement of Q in B∖Y and must consist of two such edges. For a given P, this gives, respectively, three or one variant of Q. Color d occurs on two of the 15 possible Ps: it does not miss a, and one of its three edges in A disappears when a is removed. Total **19/225**.
2. For the second row, let's start with Q. If its color is c₀, there are three edges of this color inside A∖{a}; otherwise two. For the four vertices of the complement P to be covered by it, we obtain, respectively, three or one variant of P. The color c₀ occurs on two Qs, since Y is not its edge and removes the ends of two different edges of its matching in B. Again **19/225**.
3. For the third row, we count pairs (P,j) with multiplicity in bijections f. If f(∞)∈Y, there are no options. Both colors with f(a)∈Y satisfy f(∞)∉Y, otherwise H would be closed. Each of these two colors gives five possible values of j: f(∞) is eliminated, and P is uniquely restored by the preimage. For four more colors, both f(a) and f(∞) lie outside Y. For each, we need j=f(a), after which P is again unique. It turns out **14/90** per pair (P,j).

The total average number of prohibitions over nine cells, with multiplicities, is equal to

    9·(19/225 + 19/225 + 14/90) = 73/25.

To exclude all six bijections, at least three prohibitions are needed, since each cell is included in only two bijections. We also obtain a quantitative estimate: out of 300·6 options with fixed a,Y, at least 300·(6−2·73/25)=48 remain. The repeated ban only improves this assessment. The initial triple H is uniquely determined by the finished partition as the only triple of composition 1A+2B, and S is the only triple inside B. This means that in each such coloring there are **at least 7·16·48=5376 different suitable partitions**.

In the case of K₁₆, remove one vertex from the first eight. K₁₅ of the type considered will arise. When returning a vertex in each color, it is joined by its only edge. This completes the proof.

## Testable example without symmetry

The example is attached as 15 lists of edges indicating part A. To prove the absence of non-trivial symmetry, we complete each color on 16 vertices by adding ∞ to the missing vertex. For a color, we write a sorted list of 14 profiles of the cycle lengths of its combination with other colors. All 15 lists in the example are different. This means that the K₁₅ symmetry, which preserves color classes up to permutation, fixes each color and each vertex it skips.

For this coloring, the first 120 triples of H are allowed; In total, 74,300 successful partitions of this type were obtained. The smallest number of extensions for one valid H is 574. For the first anchor, all 1800 options are tested directly: connectivity for each color gives 684 successes. Three rows of the table were given, taking into account the multiplicities of 228, 228 and 420 prohibitions on 300 matrices. These tests illustrate the conclusion; its generality follows from the calculation above. [Coloring book](split15-example.json) · [Check](check_split15.py)

From the project directory:

```sh
python3 check_split15.py
python3 split15.py split15-example.json
```

The input of the constructor is an object with an array `colors` and a list of vertices of the first part `left`. Orders 15 and 16 are allowed, with vertices numbered starting from zero. The constructor returns ten edges and itself checks the connectivity of the entire input graph. [Constructor](split15.py)
