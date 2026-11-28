# Nine common edges in every minimum proper coloring of K₁₃ and K₁₄

**Status.** Research manuscript, November 26, 2026. The argument covers two graph orders. The arithmetic in the key bound can be reproduced with standard Python. External peer review and formal verification of the full proof are pending.

**Claim.** For every minimum proper edge coloring of the complete graph on 13 or 14 vertices, there is a single set of nine edges whose union with each color class is connected and spanning. The minimum size of such a set is nine.

The lower bound is Theorem 3.4 of Dawkins, Nappo, Tong and Zimbizi. We use @aadrianvv’s reduction to partitioning nine vertices into triples. Sections 2–4 derive a sufficient inequality and verify it for both triple systems that arise. [Original paper, Conjecture 6.1](https://arxiv.org/html/2610.22142v1) · [Reduction, Lemmas 13.0–13.2 and conditional Theorem 13](https://github.com/1337isnot1337/solved-conjectures/blob/9fdb4ff76156550fbb0562aa3e9967310d95d6ab/results/wild-number-complete-graphs/continuation/attempt3/REPORT.md)

## 1. From a coloring to a list of bad triples

A minimum proper coloring of K₁₃ has exactly 13 colors. Each color is a matching of six edges, since 13 matchings of size at most six cover 78 edges. Every vertex sees 12 distinct colors. Name each color after the unique vertex it misses.

Choose four vertices D such that their six internal edges have distinct colors and at most one of these edges has a color in D. Write k for the number of such edges. To see that this choice is possible, note that a monochromatic pair of edges disqualifies only one four-set. Thus at most 13·15 = 195 four-sets fail to be rainbow. The sum of k over all four-sets is 78·10 = 780, since each edge and the vertex naming its color belong to ten four-sets. At most 390 four-sets have k ≥ 2, and there are 715 four-sets altogether.

Let U be the remaining nine vertices. We seek a partition of U into three triples and take a tree inside each of the four blocks, including D. This gives 3+2+2+2 = 9 edges. Adding a color gives a disconnected graph exactly when some nonempty proper union of blocks has no edge of that color across its cut. Call such a set closed under the color. Its complement is also closed. Closure of D would require two internal edges of the same color, since D has even size. It therefore suffices to rule out closure of T and U ∖ T for each triple T. This accounts for all seven cuts up to complementation.

Call a color named by a vertex in U heavy if it occurs inside D, and light otherwise. There are h = 6−k heavy colors and ℓ = 3+k light colors. Call the j = 4−k colors named in D and absent from its internal edges ordinary D-colors. When k = 1, there is one exceptional D-color. Inside U each heavy color and each ordinary D-color has three edges, each light color has two, and the exceptional color has four. Indeed, if a color has q edges inside D, counting its six edges on both sides of the cut gives 2 + 𝟙[its naming vertex lies in D] + q edges inside U.

Form a **list with multiplicities**.

- For each color u in U and each of its edges xy inside U, include {u,x,y}. This describes exactly the closed triples, since parity forces a closed triple to contain the omitted vertex.
- For each heavy color and each ordinary D-color, include the three vertices of U missed by its three edges inside U. The complement of that triple in U consists of three edges of the color.
- When k = 1, let w be the unique vertex missed by the four edges of the exceptional color in U. For each such edge xy include {w,x,y}. This accounts for the remaining cases in which U ∖ T consists of three edges of one color.

The last two rules exhaust the closed six-sets. By parity they omit the vertex missed by the color, so three of its edges cover them. The list length M is 34 when k = 0 and 35 when k = 1. Let B be the family of distinct triples on the list and put b = |B|. It suffices to partition U into three triples outside B.

## 2. A necessary condition for B to meet every partition

Let dᵢ count the distinct triples in B containing i, let cᵢⱼ count those containing the pair i,j, and let P count unordered pairs of disjoint triples in B. If every partition meets B, then b ≥ 28, since there are 280 partitions and each triple belongs to exactly ten.

Fix a triple outside B. The remaining six vertices admit ten partitions into two triples, with all twenty triples distinct. Each pair must include a member of B. Summing over triples outside B gives 20b − 2P ≥ 10(84−b), since each triple is disjoint from exactly 20 triples. Hence

    2P ≤ 30b − 840.                                             (1)

Inclusion–exclusion for ordered pairs of distinct triples gives the identity

    2P = b² − b − Σᵢ dᵢ² + Σᵢ<ⱼ cᵢⱼ².

Indeed, intersecting pairs are subtracted once per common vertex, and pairs sharing two vertices are added back once. To bound the last term, put fᵢ = dᵢ−b/3 and yᵢⱼ = cᵢⱼ−b/12. Then Σfᵢ = 0 and Σⱼ≠ᵢ yᵢⱼ = 2fᵢ. Thus Σᵢ<ⱼ yᵢⱼ(fᵢ+fⱼ) = 2Σfᵢ² and Σᵢ<ⱼ(fᵢ+fⱼ)² = 7Σfᵢ². Cauchy–Schwarz gives Σyᵢⱼ² ≥ (4/7)Σfᵢ², including the case f = 0. Substituting the means gives

    28·(2P) ≥ 19b² − 28b − 12Σᵢ dᵢ².

Together with (1), this gives a **necessary condition for blocking all partitions**:

    19b² − 868b + 23520 − 12Σᵢ dᵢ² ≤ 0.                       (2)

## 3. Bounding the sum of squares before removing duplicates

Let sᵢ count occurrences of i in the full list of length M. Let aᵢ and cᵢ be its degrees in the edges inside U of light colors and ordinary D-colors, respectively. Here cᵢ refers to colors, whereas cᵢⱼ in §2 refers to vertex pairs. Put mᵢ = 3 for a heavy vertex and 2 for a light vertex. Counting the three contributions to the list gives

    k = 0:   sᵢ = mᵢ + 10 + aᵢ − cᵢ,
    k = 1:   sᵢ = mᵢ +  9 + aᵢ − cᵢ + 3·𝟙[i = w].

To verify the formula, let tᵢ be the degree in heavy-colored edges. The first rule contributes mᵢ+tᵢ+aᵢ occurrences. The second contributes h−tᵢ+j−cᵢ. When k = 1, the third contributes one occurrence at each vertex other than w and four at w. In particular, sᵢ ≥ 8 throughout.

We have Σaᵢ = 4ℓ and Σcᵢ = 6j. For k = 1 at most two vertices have aᵢ = 4. Indeed, the light colors together form eight edges of a simple graph. The sum of the degrees of any three vertices is at most 8+3 = 11, since at most three edges can be counted twice. For k = 0 we always have aᵢ ≤ 3.

The following integer coefficients give the pointwise bound

    sᵢ² ≤ Aᵢ + 21aᵢ − βcᵢ + λ·𝟙[aᵢ = 4].                      (3)

| Case | A for light vertices other than w | A for heavy vertices other than w | A for w | β | λ | Upper bound on the sum of right-hand sides |
|---|---:|---:|---:|---:|---:|---:|
| k = 0 | 176 | 193 | — | 28 | 0 | 1266 |
| k = 1, w heavy | 145 | 162 | 267 | 27 | 10 | 1365 |
| k = 1, w light | 151 | 168 | 226 | 29 | 4 | 1341 |

Each row of (3) can be checked by substituting two small integers. Their ranges follow because each vertex has eight incident edges in U, at most one per color, and misses its own color. With e = 𝟙[k = 1 and i ≠ w], we have

    0 ≤ aᵢ ≤ ℓ − 𝟙[i is light],     0 ≤ cᵢ ≤ j,
    0 ≤ 8 − aᵢ − cᵢ − e ≤ h − 𝟙[i is heavy].

In the row with w heavy, equality at 1365 is impossible. It would require exactly two vertices with aᵢ = 4 and equality in (3) at every vertex. Substitution in (3) leaves only (a,c) = (0,3) for a light vertex, only (4,0) for w, and only (0,3), (3,0), (3,3), (4,0) for any other heavy vertex. After the two 4s, the remaining values of a would be multiples of three but would sum to 16−8 = 8. Moreover, Σsᵢ² has the same parity as Σsᵢ = 105. The resulting upper bounds Q on Σsᵢ² are **1266, 1363, 1341**, respectively. [Direct table check and separate maximization over degree profiles](check_bounds.py)

## 4. Removing duplicates and concluding the proof

Put r = M−b. If b < 28, the count in §2 already guarantees a partition outside B. Otherwise 0 ≤ r ≤ M−28 ≤ 7. Removing r duplicate triples removes zᵢ = sᵢ−dᵢ occurrences at vertex i, with Σzᵢ = 3r and zᵢ ≤ r for each i. Since sᵢ ≥ 8, we get

    Σ(sᵢ² − dᵢ²) = Σ zᵢ(2sᵢ − zᵢ) ≥ 3r(16−r).

Hence the left-hand side of (2) is at least

    F(r) = 19(M−r)² − 868(M−r) + 23520 − 12[Q − 3r(16−r)].

The coefficient of r² is −17, so it suffices to check the two endpoints.

| Case | M | Q | F(0) | F(M−28) |
|---|---:|---:|---:|---:|
| k = 0 | 34 | 1266 | 780 | 1080 |
| k = 1, w heavy | 35 | 1363 | 59 | 24 |
| k = 1, w light | 35 | 1341 | 323 | 288 |

The values are positive in every case, contradicting (2). Thus every admissible coloring has three suitable triples. Trees on these triples and on D give the required nine edges of K₁₃.

In a minimum proper coloring of K₁₄, each of the 13 colors is a perfect matching. Delete a vertex. The remaining K₁₃ has a minimum proper coloring, for which we can choose nine common edges. Each color attaches the deleted vertex to the connected graph by its incident edge. The lower bound in the original paper for both orders is ⌊4·7/3⌋ = 9. This completes the argument.
