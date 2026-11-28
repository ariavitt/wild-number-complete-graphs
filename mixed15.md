# Ten common edges with two mixed colors

**Proposition.** Let the minimum proper coloring of K₁₅ admit a partition of vertices 7+8, with respect to which at most two color classes simultaneously contain internal and crossing edges. Then its wild number is 10. The same is true for K₁₆ with the partition 8+8. This is a research manuscript with finite verification. External peer review is pending. The lower bound is taken from Theorem 3.4 of the original paper. [Article](https://arxiv.org/html/2610.22142v1) · [Previous case no exceptions](split15.md)

## Reduction to two matchings

Let's build K₁₅ to K₁₆ by adding vertex ∞ to the smaller part and an edge to the missing vertex of each color. A purely internal color missed a vertex in the smaller part, and a purely crossing color missed a vertex in the larger part, so that the number of mixed colors was preserved. In K₁₆ we will remove a pre-selected ∞ from one eight-vertex part. The connectivity in K₁₅ after returning ∞ is preserved in each color.

A perfect matching has the same number of internal edges in each part. It is equal to 4 for a purely internal color, 0 for a purely crossing color, and 1, 2 or 3 for a mixed color. The sum of all colors in one part is 28. One mixed color is not possible; with two their numbers add up to 4. That leaves six purely internal and seven purely crossing colors.

After removing these thirteen classes, the free internal edges constitute one perfect matching I within two parts (four pairs each). Free crossing edges form a perfect matching X between the parts. Two mixed colors split I∪X into two perfect matchings. These are alternating cycles, each with only two ways to assign colors. Therefore, listing subsets of cycles up to global color exchange exhausts all options. If there are zero mixed colors, the previous result is applied.

We number the vertices of the first part 0,…,7 with ∞=7. We normalize the internal pairs I in it to 01,23,45,67. We define the labels of the second part through X, which connects i to 8+i. There are 105 ways left to pair the vertices of the second part inside I. Enumeration of all non-trivial exchanges gives 87 normalized cases in total, without the requirement of non-isomorphism. The remaining thirteen colors are arbitrary.

## Choosing the first triple

Let's put a=6, that is, take a partner ∞ in I. In K₁₅ we look for the block H={a}∪Y, where Y is a pair of the second part. As in the previous manuscript, six vertices remain in each part. We divide the first six into three pairs P (15 options), in the second we select three single vertices J (20 options), the remaining three form a block S. The bijection between P and J completes the partition into five triples. Total 1800 options for a given Y.

The removed internal color I misses a. Each of the six retained internal colors covers a. Therefore, H is never closed in a retained internal color. For a retained crossing color f (bijection between the eight-vertex parts), H is closed if and only if Y={f(a),f(∞)}. In the graph of such forbidden pairs on the second eight-vertex part, the degree of each vertex is not higher than two. Indeed, a given vertex can be an image of a at most once, and an image of ∞ at most once.

## Exclusions from the retained classes when H is admissible

Let h(Y) be the upper bound on the number of unsuccessful options out of 1800 for the retained classes, provided that none of them closes H. We indicate it explicitly so that the check does not depend on the choice of these colors.

In the notation of the previous calculation, the cell is the correspondence P ↔ j with Q=J∖{j}. Each given pair (P,Q) occurs in 24 complete variants, taking into account the selected cell; each given (P,j) is in 60. This follows from the uniformity: there are only 1800·3 cells in complete variants, the possible (P,Q) are exactly 225, and (P,j) exactly 90. For an ordinary retained internal color that does not occupy edge Y, two of its edges remain among the first six vertices and two among the second six. For the cut S∪P∪{j}, these are two options P and one corresponding Q, and for combining two other paired blocks, these are two options Q and one P. This color gives no more than 96 prohibitions. For the color of edge Y, the second number of internal edges increases to three: the number of prohibited ones (P,Q) for these two reasons becomes 2·3+3·1=9, which gives 216 prohibitions. Therefore, the total contribution of internal colors is no more

    576 + 120·𝟙[Y is not an edge of I].

For each of the seven retained crossing colors, H∪P∪{j} is the only cut that can be closed if H is admissible. If f(a)∈Y, there are five possible values of j with unambiguous P; if f(∞)∈Y, there is none; otherwise there is one thing. The number of colors of the first category is u=2−𝟙[14∈Y], the second - v=2−𝟙[15∈Y]. Here 14=X(a), 15=X(∞), and the categories do not intersect according to the admissibility condition. The upper limit of the contribution is 300u+60(7−u−v). The sum of the two indicated boundaries is h(Y).

## Checking only exceptional colors

For each of the two new matchings M, we calculate t(M,Y) - the exact number of options out of 1800 in which ten tree edges on the blocks do not connect the color M after removing ∞. Enter

    L(Y) = 1800 − h(Y) − t(M₁,Y) − t(M₂,Y).

If H is valid for retained colors, this is a lower bound on the number of continuations. A high score with an as yet unknown admissibility is also useful: of the Y pairs incident to one vertex, the retained crossing colors can exclude no more than two. Therefore, it is enough that some vertex has the third highest incident score to be positive.

| Pair with L>0 | Maximum degree in their graph | Number of cases |
|---:|---:|---:|
| 6 | 5 | 18 |
| 6 | 6 | 15 |
| 8 | 6 | 9 |
| 18 | 6 | 36 |
| 20 | 6 | 9 |

In all 87 cases, some vertex has a third-largest incident score of at least **24**. At least one pair with this score remains valid, which means there are at least 24 completions for a suitable H. The fixed H, the triple S, and the three two-edge trees on the paired blocks give a total of ten edges (two in each of the five blocks).

The first program calculates t(M,Y) through cuts: parity reduces the check to the omitted vertex with one edge of M and unions of three edges of M. The contraction of blocks in the second program directly rechecks t for all 33 emerging local types. The type is determined by a multiset of pairs of edge end types over cells {∞}, {a}, A∖{∞,a}, Y, B∖Y. Any two matchings of the same type are translated into each other by permutations inside the cells; the enumeration of 1800 continuations is invariant under these permutations. The second program also independently lists the perfect matchings of the residual graph and checks the list of its partitions. [Computing the bounds](mixed15.py) · [Connectivity check](check_mixed15.py)

## Reproduction

The attached example has two mixed colors. Among all 6435 partitions of its 15 vertices into parts 7+8, there is no partition without mixed colors. If the `left` field is missing, the constructor itself searches for suitable parts and checks the returned ten edges on the entire input graph. [Example](mixed15-example.json) · [Constructor](split15.py)

```sh
python3 mixed15.py
python3 check_mixed15.py
python3 split15.py mixed15-example.json
```

Colorings for which there is no such cut remain outside the scope of this argument.
