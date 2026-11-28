# For K₁₅ and K₁₆, eleven common edges are sufficient

Research manuscript, November 27, 2026. For any minimum proper coloring of K₁₅ or K₁₆, its wild number lies in the interval [10,11]. For cyclic colorings of K₁₅ and corresponding extensions to K₁₆, the exact value 10 was obtained. Priority has yet to be established, and external peer review is pending. The lower bound 10 is Theorem 3.4 of the original paper. [Dawkins, Nappo, Tong, Zimbizi](https://arxiv.org/html/2610.22142v1)

## Universal upper bound

Each of the 15 K₁₅ colors is a matching of seven edges with one missing vertex. A set is *closed* if some color has no edge crossing its cut. A set is closed under a given color exactly when it consists of whole matching edges, optionally together with that color’s omitted vertex. It is enough to find four blocks of sizes 3,3,4,5 for which no non-empty proper union is closed. The tree inside each block then gives, along with any color, a connected graph. The number of edges of four trees is 15−4 = 11.

Let us choose a uniformly random ordered partition (A,B,C,D) with the specified block sizes. Up to complement, it is enough to check seven sets: A, B, C, D, A∪B, A∪C, B∪C. Their sizes are 3,3,4,5,6,7,7. For each fixed color among sets of size s exactly C(7,⌊s/2⌋) are closed, where C denotes the binomial coefficient. Therefore, for an individual cut of size s, the probability of closure is at most 15·C(7,⌊s/2⌋)/C(15,s). For s = 3,4,5,6,7 we get 3/13, 3/13, 15/143, 15/143, 35/429, respectively. Summing over the seven cuts gives 457/429. We improve the bound by accounting for two intersections.

Let us denote by a the number of distinct closed triples and by c the number of distinct closed quadruples. We have a ≤ 105, c ≤ 315. At most 21 closed triples contain any vertex x. Seven of them can be produced by a color that misses x, and each of the other fourteen colors can produce only the triple of x, its partner, and its omitted vertex.

Conditional on B being closed, the triple A is uniform among 220 triples outside B. At most 63 closed triples meet B, so at least a−63 remain outside B. Conditional on C being closed, the triple A is uniform among 165 triples outside C. At least a−84 of them are closed. A negative right-hand side still gives a valid bound.

Let Eₓ denote the closedness of X. From the sum of the probabilities of seven events, we can subtract both probabilities of intersections Eₐ∩Eᵦ and Eₐ∩E꜀. On a point-by-point basis, this preserves the upper bound of the union indicator: if two ones are subtracted, then at least three events were present. Thus,

    P(failure) ≤ 2a/455 + c/1365 + 2 15/143 + 2 35/429
                − (a/455)(a−63)/220 − (c/1365)(a−84)/165.

The coefficient of c is positive for a ≤ 105. Substitute c = 315 and set z = 105−a. The right side becomes

    851/858 − (153z + z²)/100100 ≤ 851/858.

Therefore, the probability of success is no less than 7/858. Considering the two triples to be indistinguishable, we have C(15,3)·C(12,3)·C(9,4)/2 = 6,306,300 partitions. This means that **at least 51,450 partitions** provide a suitable set of 11 edges for each coloring of K₁₅. For K₁₆ we remove one vertex. The restriction on the remaining 15 vertices has 15 colors. In each color, a single edge from a removed vertex returns it to the connected graph. This transfers the upper bound to every minimum proper coloring of K₁₆. [Checking rational arithmetic](bound15.py)

## Target number ten

It is enough to split K₁₅ into five triples, in which each triple and each union of two triples has an edge of each color intersecting the cut. These are all cuts of the five blocks up to complementation. Taking a two-edge tree in each block gives the required ten edges.

Let us fix two triples A,B for which A, B and A∪B are not closed. There are nine vertices left in U. The bad list includes every T ⊂ U of size 3 for which at least one of T, A∪T, B∪T, or U ∖ T is closed. The three remaining triples provide a complete set exactly when none are included in this list. This is again the nine point partitioning problem. For a general proof of the exact bound 10, it is enough to justify the existence of at least one pair A,B for which a successful partition exists.

For the cyclic case, we number the vertices modulo 15; a shift by one preserves the division of the edges into colors. The color class omitting 0 pairs vertices 1 to 14. Its shifts color all edges exactly when the seven pairs have different cyclic lengths 1,...,7. Indeed, for each length d there are 15 edges of the form {x,x+d} on which the shift is transitive. Multiplication of the labels by any of the eight units preserves the problem.

A complete search of 135,135 matchings yielded 631 valid initial matchings and 87 orbits when multiplied by invertible remainders. For each representative in the archive there are five explicit triples. The check constructs the corresponding ten edges and checks the connectivity for each color by direct traversal on both K₁₅ and K₁₆ after adding a vertex to the vertex omitted by each color. For K₁₆, this result applies to colorings in which removing one vertex leaves a cyclic coloring K₁₅. [Search and check](k15.py) · [Archive of 87 splits](k15-witnesses.json)
