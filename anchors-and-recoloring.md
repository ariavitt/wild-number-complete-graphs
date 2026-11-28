# Two fixed triples and recoloring three classes in K₁₅

Research note, November 27, 2026. The target is ten common edges for every minimum proper coloring of K₁₅. We give a lemma for all colorings, an example showing a limitation of the method, and a computational proof for a family that includes noncyclic colorings. The arbitrary-coloring case remains open in this project. [Definition and Conjecture 6.1](https://arxiv.org/html/2610.22142v1) · [Previous bounds of 10–11](proof-k15-k16.md)

## Every admissible pair of triples extends to a third triple

Each color has seven edges and one omitted vertex. A set is closed under a color if no edge of that color crosses its cut. Call two disjoint triples A,B an admissible pair if none of A, B and A∪B is closed under any color. The remaining set U has nine vertices.

**Lemma.** At least 18 triples T in U give a partition A,B,T,U∖T in which no cut between unions of blocks is closed. Thus every admissible pair gives at least 18 ways to construct 11 common edges with component sizes 3,3,3,6.

**Proof.** Four cuts remain to be checked: T, A∪T, B∪T and U∖T. For one color let p,q,r count its edges inside A, inside B, and between A and B, respectively. Let L ∈ {A,B,U} indicate the location of its omitted vertex. The color has m = 1 + 𝟙[L ≠ U] + p+q+r edges inside U, by subtracting the edges that meet A∪B from its seven edges. Admissibility gives p+q+r ≤ 2, since three internal edges would close the six-set. Admissibility of the individual triples also gives

    p,q ∈ {0,1},    2p+r ≤ 3−𝟙[L=A],    2q+r ≤ 3−𝟙[L=B],
    p=0 if L=A,    q=0 if L=B.

Let f count the exclusions due to this color, counting multiplicity if a triple violates several cuts. The cut T contributes m exclusions if L=U and zero otherwise. The cut U∖T contributes C(m,3). If r>0, an edge between A and B crosses both remaining cuts. If r=0, the cut A∪T can be closed only if L≠A. If p=0, the three partners of the vertices of A in U determine T uniquely. If p=1, take the one forced partner and one of the m edges inside U. The rule for B interchanges A,p with B,q. Thus

    f = 𝟙[L=U]·m + C(m,3)
        + 𝟙[r=0]·(𝟙[L≠A]·(1−p+p·m) + 𝟙[L≠B]·(1−q+q·m)).

Direct substitution for the small integers p,q,r gives

    2f ≤ 2 + 4·𝟙[L=U] + 7(p+q) + 3r − 3·𝟙[r=1].

Across all colors, Σ(p+q)=6 and Σr=9, and L=U exactly nine times. Since r takes values 0, 1 or 2 and its sum is odd, r=1 at least once. Thus 2Σf ≤ 30+36+42+27−3 = 132. At most 66 exclusions cover the 84 triples. This proves the lemma. [Exhaustive check of the local inequality](check_anchors15.py)

**Corollary.** Every coloring of K₁₅ under consideration has at least 152,250 distinct suitable partitions of sizes 3,3,3,6. Of the 455 triples at most 15·7 are closed. For any of the ≥350 admissible first triples A, count the choices for B. There are 66 edges outside A. Each of the three colors omitting a vertex of A has exactly five edges outside A, since admissibility forces the other two vertices to have partners outside. Thus at most 66−15=51 external edges can form a closed triple outside A with the omitted vertex of their color. Also, at most 24 triples B close A∪B. None of the colors omitting a vertex of A can do so. Of the twelve other colors, three have an edge inside A, each yielding five candidates B (the third vertex’s partner and one of five free edges). The other nine yield one each. At least 145 of the C(12,3)=220 triples remain. By the lemma each admissible pair has ≥18 extensions. Dividing by 3! forgets the order of the three small blocks and gives 350·145·18/6 = 152,250.

## An admissible pair with no full extension

The example file specifies a proper 15-coloring of K₁₅. For A={0,1,3} and B={2,4,5}, the lemma admits 33 third blocks. Yet **none of the 280 partitions** of the remaining nine vertices into three triples yields the target ten edges with these A,B. The verifier contracts each block and tests connectivity directly for each color.

Even the six vertices can be kept fixed. For A′={0,1,2} and B′={3,4,5} in the same coloring, 39 of the 280 partitions work. One completion uses {6,7,8}, {9,11,12}, {10,13,14}. Thus this coloring has wild number 10. The example rules out fixing an arbitrary admissible pair and proving it always extends. It was found by local search using two-color swaps on alternating cycles. Its verification is exhaustive and deterministic. [Coloring and witness](k15-dead-anchor.json) · [Verification](check_anchors15.py)

For comparison, in the first cyclic representative of the earlier archive the same pair {0,1,3}, {2,4,5} has 26 completions with the earlier bound F=−1173. Replacing the second triple by {2,4,13} gives 41 completions and F=699. A negative F alone therefore does not determine the outcome.

## Ten edges after an arbitrary replacement of three color classes

**Claim with finite verification.** Start with any cyclic minimum proper coloring of K₁₅. Extend it to K₁₆ by adding ∞ and joining it to the omitted vertex of each color. Choose any three colors and replace them by any three perfect matchings partitioning the same set of edges. Ten common edges suffice both before and after deleting ∞. The lower bound of 10 follows from Theorem 3.4 of the original paper. On K₁₅ this includes any replacement of three classes that preserves their union and properness: for each new seven-edge color join its omitted vertex to ∞. The set of three omitted vertices stays the same because the other twelve colors are fixed.

**Coverage.** The earlier exhaustive enumeration of starter matchings gives 87 representatives up to multiplication of labels by units. Choosing three colors means choosing their three omitted vertices. The C(15,3)=455 choices give 31 representatives up to cyclic shift. All 87·31 = 2697 cases are checked. [Original enumeration](proof-k15-k16.md)

In each case the union H of the three erased colors is a simple cubic graph on 16 vertices. For 2691 cases the archive contains one partition into five triples suitable for each of the twelve retained colors and every perfect matching of H. The search tested potential closed cuts by looking for perfect matchings on both sides. The witness checker instead pairs the least remaining vertex recursively with every possible neighbor and explicitly tests connectivity of the five contracted blocks. Since ∞ has just one edge of a given color, adding it preserves connectivity.

For six cases the archive contains short lists of alternatives. For every decomposition of H into three perfect matchings, the check requires **the same** alternative to work for all three and for the twelve retained colors. It enumerates decompositions by choosing two disjoint matchings and checking that the remaining edges form the third. The order of the colors is immaterial. The check encountered 24,391 decompositions of H across the cases, with possible overlap between cases. The claim covers one arbitrary three-color replacement from a cyclic starting point.

**Why the family includes noncyclic colorings.** In the first representative, swap colors 0 and 1 on their alternating cycle with vertex set {4,6,8,9,10,12,13,14}. There are now six other colors whose union with color 0 gives a Hamiltonian cycle of K₁₆, and ten for color 1. In a cyclic coloring this count is identical for every color because the shift acts transitively on colors and extends to K₁₆ fixing ∞. The resulting K₁₅ coloring is therefore noncyclic.

From the project directory run `python3 check_anchors15.py` and `python3 check_recolor15.py`. No external packages are required. [Partition archive](k15-three-colors.json) · [Search](recolor15.py) · [Independent verifier for archived witnesses](check_recolor15.py)

## Fixing only the first triple

Let A be any nonclosed triple and U the remaining 12 vertices. Call a triple T in U allowed if neither T nor A∪T is closed. For a six-set S in U let h(S) count unordered partitions of S into two allowed triples. This integer between 0 and 10 is computed from the ten pairs. For each of the 462 unordered cuts of U into six-sets S and R, put w = h(S)h(R). Let W be the sum of all weights and H the sum of weights of cuts where S or R is closed under at least one original color.

**Sufficient condition for an arbitrary coloring.** The number of full extensions of the first triple A is at least W/3−H. In particular, it suffices to prove W > 3H for at least one admissible A.

Each partition of U into four allowed triples contributes to W exactly three times, once per pairing of its four blocks. There are thus exactly W/3 candidates. The definition of an allowed triple already checks cuts given by an individual triple or its union with A. What remains are unions of two triples in U. For a fixed forbidden cut, exactly w candidates realize it, since the partitions on the two sides are chosen independently. Removing such candidates costs at most H, allowing for repeated counts. Any surviving candidate gives ten common edges by taking a tree on each of the five triples.

**Computational result.** All admissible first triples were checked in each of the 87 cyclic representatives, accounting for shift orbits. They total 31,280 across representatives. The smallest bound W/3−H is 666. The exact extension count, obtained by taking the union of forbidden partitions among all 15,400 partitions of U, ranges from 1174 to 3467. The minimum occurs, for example, in the first archived representative at A={0,5,10}. For this case the program separately enumerates all partitions and tests connectivity directly on the contracted graph for each color. Thus **every** admissible first triple works in every cyclic coloring.

All 357 admissible first triples also extend in the archived coloring with a dead-end pair. The smallest bound is 935. The exact minimum of 1373 occurs at {2,4,5}, the very triple that has zero extensions together with {0,1,3}. It remains to establish the sign of W−3H for at least one triple of an arbitrary coloring. [Full reproducible check](first_triple.py)
