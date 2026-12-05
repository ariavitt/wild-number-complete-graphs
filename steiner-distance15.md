# Ten edges within distance twenty-seven of a Steiner coloring

**Theorem.** In a minimum proper coloring of K₁₅, label each color by the vertex it misses. If at most nineteen triples are closed by exactly one color, ten wild edges suffice. A counterexample on K₁₆ requires at least 80 four-sets closed by exactly one color.

The computational ingredient also applies independently of the hypothesis on closed triples. Given a Steiner triple system on 15 vertices, color edge xy by the third vertex of the line through x and y. Every minimum proper coloring that differs from this coloring on at most twenty-seven edges, with colors labeled by their missing vertices, has a ten-edge witness.

## Reduction to a Steiner system

Write h, d and t for the counts of triples closed by one, two and three colors. Assume a counterexample with h ≤ 11. The root-cycle bound gives h + d ≥ 14. For each pair of vertices, the sum of the multiplicities of all triples containing it is three. In particular the double and triple triples together form a partial Steiner triple system: no two of them share a pair. [Multiplicity identities and root-cycle bound](rooted-search15.md#multiplicities-of-closed-triples)

Let L be the graph of pairs outside this partial system. Every vertex of L has even degree, since its initial degree is 14 and each incident line removes two edges. Using h + 2d + 3t = 105 gives

    |E(L)| = 105 − 3(d + t) = h − d ≤ 2h − 14 ≤ 8.

The left side is divisible by three. An even simple graph decomposes into edge-disjoint cycles. With zero, three or six edges this yields a decomposition into triangles unless L is a six-cycle.

To rule out a six-cycle, count incidences between its edges and single triples. Each cycle edge gives three such incidences, so the total is 18. A triple contains at most two edges of the cycle. Only the six triples of consecutive cycle vertices contain two. The h single triples can therefore supply at most h + 6 ≤ 17 incidences. This rules out the six-cycle.

Adjoin the triangles of a decomposition of L to the partial system. Every pair now belongs to exactly one line. On each original triple of multiplicity three, all three edge colors agree with this Steiner coloring. On each double triple, two agree. Only one edge per double triple and the edges of L can require a change. Their total is d + |E(L)| = h ≤ 11. The finite check below supplies a witness, contradicting the assumed counterexample.

## The boundary case h = 12

Here |E(L)| = h − d ≤ 10 because h + d ≥ 14. Its possible sizes are 0, 3, 6 and 9. Whenever L decomposes into triangles, the preceding completion changes at most h = 12 edges.

**Nine edges.** Every leave edge belongs to three single triples, giving 27 incidences. A single triple outside the triangles of L contains at most two leave edges. The twelve single triples therefore include at least three distinct triangles of L. Remove one triangle A. The remaining even graph has six edges. If it decomposes into triangles, we are done. Otherwise it is a six-cycle C. If A meets C in at most two vertices, the union contains at most two triangles: besides A, a triangle must use an edge of A between two cycle vertices and a two-edge path in C, and there is at most one such path for that pair. This contradicts the required three triangles. If all three vertices of A lie on C, they are pairwise nonconsecutive because the edge sets are disjoint. They alternate around C. Each edge of A together with its two-edge path around C now gives a triangle, and these three triangles decompose L.

**Six edges.** Only a six-cycle needs a different completion. Label its vertices 0 through 5 in cyclic order. Its edges have 18 incidences with the twelve single triples. Equality in the bound 12 + 6 = 18 forces all six consecutive three-vertex paths to occur as single triples. Each of the other six single triples uses one cycle edge, with exactly one such triple per edge. Every pair outside the cycle used by a single triple belongs to a double triple and is used by exactly one single triple. Conversely each pair of every double triple occurs this way.

This gives a short exhaustive check. Start with the six paths. For each cycle edge in order, choose a third vertex for its additional single triple, rejecting a second cycle edge or a repeated outside pair. Old vertices retain their names and a new vertex receives the next unused name. Decompose the resulting outside pairs into triangles in every possible way to obtain the double triples. There are four resulting templates with the cycle labels fixed. This search allows every actual coloring, even though it does not require that the local data extend to one. [Six-cycle checker](check_steiner_hexagon15.py)

The six double triples together with the six cycle edges cover 24 pairs. Keep every triple of multiplicity three outside these pairs. On the 24 pairs the checker enumerates triangle decompositions, giving weight two to a double triple, one to a single triple and zero to every other triangle. The weight is exactly the number of original edge colors retained by choosing that triangle as a Steiner line. In all four templates the maximum total weight is 12. Thus a full Steiner system agrees on all outside edges and at least 12 of the 24 inside edges. This puts the original coloring within the verified radius of twelve.

## The boundary case h = 13

Now |E(L)| = 13 − d ≤ 12, and its size is divisible by three. A triangle decomposition of L gives a Steiner coloring at distance at most 13. The remaining cases use a radius of 14.

**Twelve edges.** Here d = 1. Form G from the twelve leave edges and the three pairs of the only double triple. Each pair in G occurs in a single triple. All pairs of that single triple belong to G, since a triple of multiplicity three uses its entire pair multiplicities. Every vertex incident with G has even degree, since its complement in K₁₅ consists of edge-disjoint triples of multiplicity three. A vertex incident with a leave edge has degree at least four: the three distinct single triples using that edge require three different additional neighbors. A vertex incident only with the double triple also cannot have degree two: a single triple on either incident pair must differ from the double triple. Hence the minimum positive degree is four.

There are fifteen edges in G, so it uses at most seven vertices. At most five vertices cannot carry fifteen edges. On six vertices fifteen edges would give odd degrees. On seven vertices the only possible degree sequence is 6,4,4,4,4,4,4. The complement within these seven vertices consists of an isolated vertex and a six-cycle or two disjoint triangles. In G the vertex of degree six belongs to nine triangles, one per edge among its neighbors. Among the six neighbors themselves the triangles are independent triples of the complementary graph: there are two for a six-cycle and zero for two disjoint triangles. In either case G has at most eleven triangles. The thirteen single triples and the double triple would require fourteen distinct triangles. This excludes the twelve-edge case.

**Nine edges.** The 27 incidences of leave edges in thirteen single triples force at least one triangle in L. Remove one. As in the twelve-single-triple case, every nondecomposable possibility is a six-cycle with an edge-disjoint additional triangle. That triangle meets the cycle in at most two vertices and the resulting graph contains at most two triangles. With the cycle labeled and new vertices named in order, the checker handles all sixteen such placements (one disjoint, six sharing a vertex, nine sharing a nonadjacent pair).

**Six edges.** The only nondecomposable leave is a six-cycle. The checker below handles this and the sixteen nine-edge placements with the same enumeration.

Let a single triple use r leave edges. First choose a subset of all triangles with r ≥ 2. Their vertices are already among the leave vertices. Each leave edge has demand three; subtract the incidences already chosen. Fill every remaining demand with a triple using just that edge of the leave, naming any new vertex in order of appearance. Throughout the enumeration a pair outside the leave can occur in at most one single triple. At most one single triple can have r = 0: for a six-cycle, the six possible two-edge triples give at most 13 − n₀ + 6 incidences, which must reach 18. For a nondecomposable nine-edge leave, at most two three-edge triangles give at most 2(13 − n₀) + 2 incidences, which must reach 27, forcing n₀ = 0. The checker tries all choices for a final zero-edge triple when required.

The outside pairs of the single triples are precisely the pairs of the double triples. Decomposing those pairs in all possible ways recovers every candidate set of doubles. For each candidate, maximize the retained edge colors over triangle decompositions of the union of the outside pairs and L, using the same weights as for h = 12. No candidate survives on the sixteen nine-edge placements. On the six-cycle, eight enumerated templates have minimum completion distance twelve and six have minimum distance fourteen when the multiplicity-three lines are retained. The radius-fourteen check below covers all of them. [Local enumeration](check_steiner_leaves15.py)

## The boundary case h = 14

Here |E(L)| = 14 − d is divisible by three. Completing a triangle decomposition of L changes at most fourteen edges, within the verified radius. The only possible nondecomposable leave sizes are six, nine and twelve.

**Nine and twelve edges.** An even simple graph with nine edges decomposes into cycles with lengths 9, 5+4, 6+3 or 3+3+3. The last case already decomposes into triangles. For each of the other three possibilities, fix the first cycle, choose any subset of its vertices to lie on the second, introduce the requisite number of new points, and try every cyclic order. Discard repeated edges. This gives 60 distinct labeled edge sets before testing triangle decomposability; isomorphic graphs can occur more than once. For every nondecomposable chart the single- and double-triple enumeration described above, with fourteen singles and all remaining zero-edge triples allowed, gives no surviving template.

For twelve edges there are 36 incidences with fourteen single triples. If k single triples are triangles of L, the incidence count is at most 28 + k, so L contains at least eight distinct triangles. Remove one. Its even nine-edge remainder is either triangle decomposable, in which case L is too, or occurs in the charts just described. Reattaching an edge-disjoint triangle in all ways yields 1,835 labeled charts. Every chart containing at least eight triangles decomposes into triangles. [Chart and multiplicity checks](check_steiner_fourteen15.py)

**Six edges.** Only the six-cycle needs a further test. Enumerating fourteen single triples as for h = 13 now allows up to two single triples avoiding the cycle. The checker adds these recursively and tests all placements on existing and fresh vertices. Every surviving template has eight double triples. Together with the six leave edges their pairs form a graph G with thirty edges. All other pairs belong to unchanged multiplicity-three lines.

| Minimum changes on G with the outside lines fixed | Enumerated templates |
| ---: | ---: |
| 13 | 66 |
| 14 | 714 |
| 15 | 204 |
| 16 | 138 |
| 18 | 84 |

The first two rows are within the verified radius. For each template in the other three rows, choose the lexicographically first triangle decomposition of G. Its ten triangles, together with the outside lines, define a full Steiner system. This produces 127 distinct labeled lists of ten lines. The original coloring agrees with this Steiner coloring on every edge outside G. [Generator](check_steiner_fourteen15.py)

**Checking all colorings on the thirty edges.** Embed each ten-line pattern into every catalog system by an injective point map preserving its lines. Whenever two points of a line are assigned, the third is forced; whenever another free image is needed, try every unused point. This gives 54,557 embeddings and 3,046 distinct sets of ten image lines counted across the 80 base systems. Completeness of the catalog and simultaneous relabeling of missing colors justify using only these bases.

For each image, retain the base coloring off G. For color c the free vertices are precisely the neighbors of c in G: each erased Steiner line through c frees its opposite pair in that matching. All other vertices retain their original partners or, for c itself, remain unmatched. Enumerate every perfect matching of those free vertices using edges of G. Each resulting color matching is tested for connectivity against the base system's bank of 64 five-triple partitions. For each tuple of choices, one per color, verify that the sets of successful partitions have a common member. This check even allows distinct colors to choose the same edge, so it covers all proper redraws. A branch terminates early if some surviving partition works for every choice of every remaining color. Every image passed. Reversing the initial order of pattern lines reproduced the embedding and image counts. [Embedding and connectivity checker](steiner_distance15.cpp)

## Fifteen singly closed triples

**Reduction.** If h = 15 and a minimum proper coloring of K₁₅ has no ten-edge witness, its leave L is a six-cycle. Consequently d = 9 and t = 24. The leave consists of the pairs outside every double and triple line. It has 15 − d edges, a multiple of three. Whenever it decomposes into triangles, the resulting Steiner coloring agrees on all but at most fifteen edges. The radius-fifteen check covers those cases.

**Fifteen leave edges.** In this case d = 0. All fifteen single triples are distinct triangles of L, and each leave edge lies in three of them. Every incident vertex has even degree at least four. The graph has at most seven nonisolated vertices; fifteen edges on six vertices would give the complete graph with odd degrees. On seven vertices its degree sequence must be 6,4,4,4,4,4,4. The triangle count in the twelve-edge argument for h = 13 bounds its number of triangles by eleven. This contradicts the required fifteen.

**Twelve leave edges.** The 36 incidences of the leave edges with single triples require at least six triangles of L, since fifteen triples with k of them contained in L supply at most 30 + k incidences. Removing one triangle leaves an even nine-edge graph. If that graph decomposes into triangles then so does L. The previous cycle construction covers all other possibilities. Of the 1,835 labeled charts, nine contain at least six triangles and have no triangle decomposition. On each of these nine charts the exhaustive local multiplicity check gives no surviving template.

**Nine leave edges.** Of the 60 nine-edge charts in the cycle construction, 54 have no triangle decomposition. The local check on these produces 40 templates at completion distance thirteen and 26 at distance sixteen, with outside lines fixed. The former are covered by the distance bound. For the latter, take the first decomposition of the residual graph in the same deterministic order as for h = 14. This gives twenty patterns of nine lines. If any such template occurred in a coloring, its decomposition together with the outside lines would embed the pattern in a Steiner system of order fifteen. All twenty patterns have zero embeddings across the 80 catalog systems. This excludes these templates. [Local checker](check_steiner_fifteen15.py) · [Embedding checker](steiner_distance15.cpp)

**Six leave edges.** An even six-edge graph either decomposes into triangles or is a six-cycle. The latter occurs in an actual coloring even when the residual graph consisting of the cycle and the pairs of the double triples has no triangle decomposition. The archived coloring has 15 single, 9 double and 24 triple lines. Its 33 residual pairs admit no triangle decomposition, so no Steiner completion keeps all 24 triple lines. The five triples **(0,1,2), (3,4,6), (5,7,9), (11,12,13), (8,10,14)** give a common ten-edge witness for every proper redraw of the 33 residual edges that preserves the outside and the missing-vertex labels. The checker validates all 105 edge colors and tests the absence of a residual triangle decomposition. For each color it retains the matching outside the residual graph, then pairs the free vertices in every possible way using residual edges. All 58 candidate color matchings connect the five blocks. [Coloring and partition](steiner-six-cycle15-example.json)

**All exteriors of the archived residual graph.** Fix just the 33 residual pairs of the archived example and allow the other 72 pairs to be decomposed into multiplicity-three lines in every possible way. Covering an uncovered exterior pair by each available triangle in turn gives exactly 6,144 decompositions. For each one, enumerate the residual matchings of every color on its free vertices, and find a partition that connects all 58 possible full color matchings simultaneously. A bank of 1,024 five-triple partitions sufficed for all 6,144 exteriors. The checker tests the selected witness again by direct connectivity. Thus this entire residual graph, up to vertex relabeling, is excluded from a counterexample, even though it has no triangle decomposition. [Exact exterior check](check_steiner_exterior15.py)

### All six-cycle residual graphs

Let w count the single triples containing two cycle edges. Such a triple is a path through one of the six cycle vertices. No triple contains three cycle edges. Each cycle edge lies in three single triples, so there are 18 cycle-edge incidences in fifteen triples. The numbers containing two, one and zero cycle edges are respectively w, 18 − 2w and w − 3. In particular 3 ≤ w ≤ 6.

Fix the six cycle labels. Choose w path centers up to rotation and reflection. Fill the outstanding demand of each cycle edge with distinct third points, excluding paths already handled and repeated outside pairs. For each edge list the old third points in increasing order, then introduce any new points in order of first appearance. Add w − 3 zero-edge triples on existing or fresh points. Each new point of a zero-edge triple receives the next unused label. The last such triple cannot introduce a new point: its only two incident outside pairs would force the very same triangle to be both single and double. If an existing outside pair has no common neighbor, the last triple must touch one of its endpoints to create any triangle containing it.

Every outside pair of a single triple belongs to a double triple, and the pairs of all nine double triples occur exactly once among the singles. Accordingly the 27 outside pairs must admit a triangle decomposition avoiding the zero-edge single triples. Add back the six cycle edges to obtain the 33-edge residual graph G. All 72 other pairs lie in the 24 multiplicity-three lines. Subsequent checks allow arbitrary proper residual matchings, so the marks distinguishing the cycle and original triples may be dropped. The generator relabels the nonisolated vertices using adjacency refinement and branching and stores the resulting adjacency rows. Two graphs that produce identical rows have an explicit relabeling; missing isolated vertices are restored to give fifteen points. [Generator](check_steiner_sixcycle15.py)

| Path centers w | Distinct labeled outputs of the generator | Residual graphs up to relabeling |
| ---: | ---: | ---: |
| 3 | 17 | 2 |
| 4 | 141 | 20 |
| 5 | 211 | 72 |
| 6 | 1,264 | 71 |

The union contains **122** residual graphs; a graph can arise in several rows. For each graph, enumerate all exterior triangle decompositions by choosing an uncovered pair and trying every possible third vertex. Each exterior line abc fixes the edges ab, bc and ca in colors c, a and b. For each color c all remaining partners must be paired on the residual neighbors of c using residual edges. Enumerating all perfect matchings there permits every actual coloring, even when the independent color choices also include incompatible tuples.

All 122 graphs admitted local matching choices. Exactly 90 admitted an exterior triangle decomposition. Across these representatives the checker visited **571,512** labeled exterior completions. The separate Python exact-cover routine reproduced the counts of 90 extendible graphs and 571,512 completions. It selects partitions from a deterministic bank of 1,024 layouts. For any complete color matching, a failed layout has a closed single block or a closed pair of blocks. These cuts consist of the missing vertex and one matching edge, or of three matching edges, respectively. These tests select candidate witnesses. The checker independently contracts the five blocks and verifies connectivity along the actual edges of every relevant matching.

For 571,504 completions one partition from the bank worked for every color choice. For the other eight the checker branched on color choices, certifying a branch as soon as a surviving partition worked for its selected prefix and all remaining options. Every branch passed. Thus every coloring with the six-cycle leave at h = 15 has a ten-edge witness. Together with the other leave sizes above this proves the full fifteen-single case. [Exterior enumeration and witness checker](steiner_exteriors15.cpp)

## A stability bound at distance 27

Fix one rooted Steiner coloring and take all five-triple partitions that connect all its colors. Let N be their number. For each triple or six-set S, count how many of these partitions contain S as a block or a union of two blocks, respectively. Write this frequency as f(S). The checker chooses the block containing the least remaining point at each step. It rejects a partial partition whenever an original color already closes a chosen block or a union of two chosen blocks. Every good partition appears exactly once.

Consider any replacement matching M for color c, still missing vertex c. Sum f over the seven triples consisting of c and one edge of M and over the 35 six-sets consisting of three edges of M. A disconnection must close one of these cuts, since the smaller component side uses at most two blocks. This sum upper-bounds the number of original good partitions lost to M. For each color and each cost k, maximize the sum over its matchings with k new edges. The checker pairs the least remaining vertex with each possible partner and visits all 135,135 matchings for each c. The original matching has bill zero.

A dynamic program combines these fifteen tables. With budget b, either leave the next color unchanged or spend k ≤ b and add its maximum bill to the previous bound at budget b − k. Summing bills permits a partition to be lost more than once and permits incompatible replacement matchings, both safe overestimates. For an actual coloring the sum of costs is exactly its edge distance from the base. Whenever the resulting bill is less than N, at least one partition still connects all colors. The test gives a radius of at least **27 for every one of the 80 catalog systems**, with at least 203 surviving partitions at that budget. In particular any coloring with h ≤ 27 and a triangle-decomposable leave has a witness, since completing the leave changes at most h edges. [Stability checker](steiner_distance15.cpp)

## Sixteen singly closed triples

The possible sizes of L are 0, 3, 6, 9, 12 and 15, since |E(L)| = 16 − d is divisible by three. The stability bound settles every triangle-decomposable leave. Only the following cases require more work.

**Fifteen edges.** There is one double triple. The residual graph G has 18 edges and even degrees, since its complement consists of multiplicity-three lines. A vertex incident to a leave edge has at least four neighbors: that edge lies in three distinct single triples. A vertex of degree two incident only to the double triple would need another triple on the very same neighbors. Thus all positive degrees are at least four. In fact, a vertex of the double triple cannot have degree four. Of its four neighbors call the other two vertices of the double triple a,b and the remaining neighbors x,y. The leave edge to x needs three distinct single triples and therefore uses all the other neighbors as third points. The same holds for y. The pair to a would then occur in two single triples as well as the double, exceeding multiplicity three.

There are at least seven active vertices (six carry at most fifteen edges) and at most nine. Three degrees are at least six and the degree sum is 36, so eight or nine active vertices are impossible. On seven vertices four have degree six and three have degree four. The four higher-degree vertices form a clique and are the entire neighborhood of each of the other three. At a lower-degree vertex every incident edge lies in three single triples. Each pair of high vertices therefore occurs in a single triple with each of the three low vertices. This exhausts its multiplicity and rules out the required double triple among the high vertices.

**Nine and twelve edges.** For nine edges the cycle lists used at h = 14 cover all nondecomposable leaves. For twelve edges the 36 incidences with sixteen single triples force at least four triangles in L. Removing one triangle gives an even nine-edge remainder, which must itself be nondecomposable if L is. Reattaching every possible edge-disjoint triangle covers the twelve-edge charts. After relabeling, there are eight relevant nine-edge leaves and ten twelve-edge leaves.

For each chart, choose singles using two or three leave edges, then fill the remaining edge demands (three per leave edge) with singles using one. Add the remaining singles wholly outside L, rejecting repeated outside pairs. New vertices receive labels in order of first use. The last outside single cannot introduce a new point, since its two incident pairs would force the same triple to be a double. Require the outside pairs to split into doubles disjoint from the singles. Adding back L gives thirteen residual graph classes for the nine-edge leaves and none for the twelve-edge leaves. [Chart enumeration](check_steiner_sixteen15.py)

**Six edges.** Only the six-cycle is nondecomposable. If w singles are two-edge paths, the counts of singles with one and zero cycle edges are 18 − 2w and w − 2. Try w = 2 through 6 and all path-center sets up to the dihedral group. Fill outstanding cycle-edge demands with third points as above. The remaining task is to add w − 2 zero-edge singles and ten doubles so that their two families have the same set of outside pairs, including the outside pairs already supplied by paths and one-edge singles.

The generator maintains the two pair sets. Any pair on exactly one side must be supplied by exactly one new triangle on the other. Choose such a pair and try every admissible third point, respecting the unused triangle slots, pair disjointness on each side, the excluded cycle edges, and the prohibition on a triangle being both single and double. If a side needs D outstanding pairs and has s slots, the next triangle may use at most 3s − D pairs outside that demand. An empty frontier with nonempty slots can start a separate component: try every next zero-edge single in that case. New labels are assigned consecutively. This covers every completion, including components disjoint from those already constructed. The zero-slot leaves give 19,410 distinct labeled residuals and **1,566** classes after relabeling. Replaying this generator at the previous boundary reproduced the same 122 graph representatives as the earlier enumeration. [Six-cycle generator](sixcycle16.cpp)

For every representative G, all edges outside G must decompose into multiplicity-three lines. Enumerate those triangle decompositions and apply the exterior witness checker from h = 15, with the exterior size calculated from G. The free partners in color c are exactly its residual neighbors. Each certificate is checked by direct connectivity for every color option covered by its branch. Across the 1,579 representatives, 1,421 permitted exterior completions and all had local matching options. The checker verified **1,641,022** exterior completions; 12,397 required branching on color choices. The remaining completions had a single certified partition for all local choices. This covers every actual coloring even though the search also admits incompatible choices. Together with the other leave sizes, this completes h = 16. [Exterior checker](steiner_exteriors15.cpp)

## Seventeen singly closed triples

For h = 17 the leave has 17 − d edges, a multiple of three. A triangle decomposition gives a Steiner coloring at distance at most 17 and is covered by the radius-27 bound. The remaining sizes are 6, 9, 12 and 15.

**Fifteen leave edges.** There are 45 incidences between leave edges and single triples. If k single triples are triangles in the leave, the incidence count is at most 34 + k. Thus the leave contains at least eleven triangles. In an even graph of fifteen edges with that many triangles, there must be two edge-disjoint triangles. To see this, fix one triangle A and suppose every other triangle shares an edge with A. For each vertex outside A let j count its neighbors in A. The additional triangles number exactly the sum of binomial(j,2). At most twelve edges are available outside A's own three edges. With q vertices seeing all three points of A, at most floor((12 − 3q)/2) other vertices can see two. For q ≤ 2 this supplies at most nine additional triangles; ten are necessary. If q = 3, at least one other vertex must see two points, leaving at most one edge with both endpoints outside A. That edge cannot make all three degree-three vertices even. If q = 4, those four vertices have odd degree and no further edge is available.

Remove the two edge-disjoint triangles. The nine-edge remainder must be nondecomposable if the original graph was. Therefore the twelve-edge charts from the previous construction, **before** any triangle-count filter, include the intermediate remainder up to relabeling. Take its nondecomposable representatives and add a triangle in every possible placement. After testing for at least eleven triangles and discarding decomposable graphs only one fifteen-edge class remains. Its single-triple demands and double-triple decomposition have no joint solution.

**Nine and twelve leave edges.** There are again eight nondecomposable nine-edge classes. For twelve edges the incidence inequality requires at least two triangles in the leave, so one can be removed to obtain a nine-edge remainder. There are 46 nondecomposable twelve-edge classes passing the triangle-count filter. Filling the edge demands as at h = 16 yields 132 residual graph classes in the nine-edge case and one in the twelve-edge case. An exterior replay without symmetry pruning checked all 561,600 labeled completions of these graphs. [Leave and multiplicity enumeration](check_steiner_sixteen15.py)

**Six leave edges.** For a six-cycle the number w of two-edge single triples now ranges from 1 to 6. There are 18 − 2w one-edge singles, w − 1 zero-edge singles, and eleven double triples. The simultaneous completion search from h = 16 uses these slot counts. It produces no graph for w = 1 and 271,320 distinct labeled residuals in total. Relabeling the 39-edge graphs gives 17,572 classes. [Six-cycle generator](sixcycle16.cpp)

**Exterior verification.** At a node of the exterior triangle search, let U be the vertices isolated in the residual graph that have appeared in no chosen exterior line. Any permutation of U fixes the residual graph and the chosen lines. Fix the currently selected uncovered pair pointwise. The possible third vertices in U outside that pair are interchangeable. It suffices to keep one and to remove all newly used vertices from U for that branch. Relabeling vertices and their missing colors transports a ten-edge witness back to the original coloring. This reduction makes no assumption that the initial coloring itself has any symmetry. The checker still verifies connectivity of each accepted partition on the actual matching edges. [Exterior checker](steiner_exteriors15.cpp)

All 17,705 residual graphs passed the local matching test, and 15,082 admitted exterior lines. With isolated-point symmetry reduction, 852,346 exterior completions were checked; 20,773 used branching on matching choices. The replay without isolated-point pruning verified all **3,764,107** labeled exterior completions across the same representatives, with 86,195 requiring branching. Omit the final command’s optional flag to reproduce this larger count. This completes the seventeen-single case.

### A restriction at eighteen singles

If h = 18 and d = 0, the residual graph equals the leave and has eighteen edges. Each edge lies in three distinct single triples. Its incident vertices have even degree at least four, so there are seven, eight or nine of them. Every degree-four vertex and its four neighbors span a five-clique: for each incident edge the other three neighbors must all occur as third points of a single triple.

With nine vertices all degrees would be four, giving a disjoint union of five-cliques, impossible on nine vertices. With eight vertices the degree sequence is 6,6,4,4,4,4,4,4. Adjacent degree-four vertices have the same closed neighborhood, the five-clique. The six degree-four vertices must therefore split into groups of three to five, one group per such clique. The only split is three plus three. Each group would be adjacent to both degree-six vertices, which must also be adjacent to each other. This forces degree seven.

With seven vertices the degrees are 6,6,6,6,4,4,4. The graph is a four-clique joined to three further vertices having no edges among them. Its eighteen edges decompose into triangles: split the six edges of the four-clique into its three perfect matchings and assign a different matching to each of the other three vertices. Join each matched edge to its assigned vertex. The distance-27 result applies. Hence an h = 18 counterexample would need a nondecomposable leave with 6, 9, 12 or 15 edges.

## Eighteen singly closed triples

The preceding degree argument covers an eighteen-edge leave. The radius-27 theorem covers any triangle-decomposable leave. For h = 18, this leaves nondecomposable graphs with 6, 9, 12 or 15 edges.

**The larger leaves.** A twelve-edge leave now need not contain a triangle. If it does, removing one triangle gives a nine-edge chart from the earlier cycle construction. Otherwise a decomposition into simple cycles uses one of the length partitions 12, 8+4, 7+5, 6+6 or 4+4+4. Glue cycles in every possible way along subsets of their vertices, discarding edge overlaps. This gives 95 nondecomposable twelve-edge classes in total. For a fifteen-edge leave the 45 incidences of leave edges with eighteen single triples require at least nine triangles: k triangles allow at most 36 + k incidences. Remove one triangle and attach it in all possible ways to the twelve-edge representatives. A nondecomposable fifteen-edge leave must have a nondecomposable remainder, and nine classes pass the triangle-count test.

For each leave the multiplicity search selects singles using at least two leave edges, fills the other leave demands, adds zero-edge singles and decomposes their outside pairs together with the outside pairs already present into doubles. With eighteen singles, the eight nondecomposable nine-edge leaves give 1,467 residual classes. The twelve-edge leaves give nine, and the fifteen-edge leaves give none. The table below records the resulting case counts. [Leave generator](check_steiner_sixteen15.py)

**Six-cycle.** Of eighteen single triples, w can be two-edge paths, 18 − 2w use one cycle edge, and w use none, for 0 ≤ w ≤ 6. The outside pairs form twelve double triples. The simultaneous search checks both decompositions with these slot counts. It finds no candidate at w = 0 or 1. At the end of the search it has 4,431,212 distinct labeled 42-edge residual graphs. Adjacency refinement, branching on indistinguishable vertices, and sorting the resulting adjacency rows reduce this list to 234,455 representatives. An additional check on the previous boundary reproduced the exact list of 17,572 representatives produced by the Python relabeling routine. [Six-cycle generator and relabeling](sixcycle16.cpp)

| Leave edges | Residual graph classes | Classes with an exterior completion | Exterior completions checked after symmetry pruning |
| ---: | ---: | ---: | ---: |
| 6 | 234,455 | 166,767 | 3,174,923 |
| 9 | 1,467 | 1,348 | 213,413 |
| 12 | 9 | 7 | 4,280 |
| 15 | 0 | 0 | 0 |

Across all 235,931 representatives, the exterior checker verified 3,392,616 completions after pruning branches equivalent under permutations of unused isolated vertices. In 268,836 completions it branched on individual local matching choices to certify the witnesses. Each accepted partition was checked by contracting its five triples and testing the matching edges for connectivity. This establishes the h = 18 case. [Exterior checker](steiner_exteriors15.cpp)

### A restriction at nineteen singles

For h = 19 a leave with eighteen edges has exactly one double triple. The residual graph G, which also includes the three pairs of that double, has 21 edges. The degree argument at h = 16 still applies: all positive degrees are even and at least four, and each point of the double has degree at least six. Every degree-four vertex is outside the double and its closed neighborhood is a five-clique. Adjacent degree-four vertices therefore have identical closed neighborhoods and form groups, one per such clique.

The degree sum is 42. There are at least seven active vertices, and the three required degrees of at least six imply at most nine. On nine vertices there must be three degree-six vertices (the double) and six degree-four vertices. Each group of degree-four vertices has at least two members. If its clique contained two high vertices, their pair would occur in a single triple with each group member, exceeding its remaining multiplicity of one. Thus every group has size four or five, which cannot partition six.

On eight vertices there are five high vertices of degree six and three of degree four. Each high vertex has exactly one nonneighbor among the other seven. A group of three low vertices contributes six low-high edges, leaving more than ten edges needed among the five high vertices. If the groups have sizes two and one, there are ten low-high edges, so the high vertices form a clique and must each have two low neighbors. The two high vertices outside the first group's clique have at most one. If all three groups are singletons, each low vertex sees four high vertices, leaving nine high-high edges. The two high vertices of the missing high-high pair must each see all three low vertices to reach degree six. This contradicts the clique neighborhood of any low vertex.

On seven vertices 21 edges give K₇. Choose a Steiner triple system on those seven points and relabel one of its lines as the given double. Removing this line decomposes all eighteen leave edges into triangles. The radius bound therefore excludes this case as well.

For twelve leave edges the same 95 nondecomposable charts exhaust the possibilities. For fifteen leave edges the incidence inequality now requires at least 45 − 2 · 19 = 7 triangles. Remove one and add it back to each nondecomposable twelve-edge chart in every placement. Exactly 41 fifteen-edge charts pass the triangle-count test. Filling the edge demands at h = 19 gives the following counts. [Leave generator](check_steiner_sixteen15.py) · [Exterior checker](steiner_exteriors15.cpp)

For nine leave edges, select every feasible subset of triples meeting the leave in two or three pairs. Record the leave, the outside pairs already used, the multiset of still-requested leave pairs and the number of singles that must avoid the leave. From each such record, fill the one-edge singles and run the simultaneous single/double search used for the six-cycle. Repeating this procedure at h = 18 reproduces all 1,467 nine-edge representatives of the separate decomposition search. At h = 19 it yields 21,927 classes. [Seed enumeration](check_steiner_sixteen15.py) · [Simultaneous search](sixcycle16.cpp)

| Leave edges | Leave classes | Residual classes | Classes with an exterior completion | Exterior completions checked after symmetry pruning |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 8 | 21,927 | 18,975 | 965,321 |
| 12 | 95 | 65 | 33 | 26,416 |
| 15 | 41 | 3 | 0 | 0 |

Every exterior completion in the table passed the ten-edge witness check. Thus at h = 19 a counterexample would require a six-cycle leave.

## Nineteen singly closed triples and a six-cycle leave

The six-cycle has eighteen incidences with the nineteen singles. If w single triples cover two cycle edges, exactly 18 − 2w cover one and 1 + w cover none. A two-edge single consists of a cycle vertex and its two neighbors. Mark its center on the six-cycle. The 64 choices of marked vertices have 13 orbits under rotations and reflections. For each orbit the simultaneous search fills the one-edge singles, the zero-edge singles and the thirteen doubles as at the previous boundary. Every resulting residual graph has 6 + 3 · 13 = 45 edges. The following counts are up to vertex relabeling within a row. The same graph can occur in more than one row. [Generator](sixcycle16.cpp) · [Orbit and union checks](check_steiner_hexagon19.py)

| Number of marked centers | Representative masks | Residual classes in the corresponding masks |
| ---: | --- | --- |
| 0 | 0 | 0 |
| 1 | 1 | 1,594 |
| 2 | 3, 5, 9 | 29,392 · 42,403 · 22,940 |
| 3 | 7, 11, 21 | 130,547 · 440,848 · 165,352 |
| 4 | 15, 23, 27 | 527,686 · 947,216 · 556,074 |
| 5 | 31 | 2,035,173 |
| 6 | 63 | 871,916 |

The union contains **3,573,886** distinct graphs. In each graph G and color c, the local edges of color c must form a perfect matching on the neighbors of c using edges of G. Every residual edge has exactly one owner. The checker removes an option if it uses an edge required by another color or omits an edge that only this color can own. It repeats these deductions and rejects a graph if a color has no option or if an edge has no possible owner. This rules out 28,796 graphs locally. The exterior triangle search uses the same isolated-point symmetry as at h = 17. [Exterior and connectivity checker](steiner_exteriors15.cpp)

**Finding a partition for a whole exterior completion.** Fix the exterior lines. For each three- or six-point shore S, test whether some color c can close it. The unmatched point c must be inside an odd shore and outside an even one. Every fixed edge of c must stay on one side. Write N for the neighbors of c in G. Both induced graphs on N ∩ S and N ∖ S must have perfect matchings. The last condition is tested by pairing the least remaining point with each available neighbor in turn. These conditions include every possible closing matching of c, even when different colors would make incompatible choices.

Search for five disjoint triples by always choosing the triple containing the least unused vertex. Reject a block, or its union with an earlier block, if it can be closed. In any disconnected graph on the five contracted blocks, a component has at most two blocks. Thus a partition passing these tests works for every admissible local matching. The checker independently contracts the five triples and traverses the actual matching edges for each color option. Where the universal search fails, the earlier bank of partitions and the search over compatible matching tuples provide certificates. Branches assigning the same residual edge to different colors can be discarded.

Of the union, 1,697,604 graphs admitted both local options and an exterior completion after the deductions. All **13,377,863** exterior completions visited after symmetry reduction passed, with 188 requiring branching on local matching choices. As a cross-check, the earlier checker, run on all 1,594 graphs for a single marked center, verified the same 6,691 exterior completions across 831 graphs. Combining the six-cycle check with the preceding nine-, twelve-, fifteen- and eighteen-edge cases proves that ten edges suffice at h = 19.

## A restriction at twenty singles

An eighteen-edge leave at h = 20 has exactly two doubles. The residual graph G has 24 edges and all its degrees are even. A vertex incident to a leave edge sees the other three points needed to complete that edge in three distinct singles, so has degree at least four. A degree-two vertex incident only to double edges would have to repeat the same triple to supply a single on either edge. This is impossible. A degree-four vertex incident to just one double is also impossible: its two leave edges force all three other neighbors as third points, using each incident double edge twice in singles. A degree-four vertex outside both doubles has a five-clique as its closed neighborhood.

The two doubles share at most one vertex. At least four vertices are therefore incident to exactly one double and have degree at least six. The degree sum of 48 gives at most ten active vertices, and 24 edges require at least eight. At most one degree-four vertex can be the intersection of the doubles. Two adjacent degree-four vertices outside both doubles have identical closed neighborhoods. Consequently these vertices split into cliques of size j ≤ 5, each joined to a clique on 5 − j other vertices. Here the other vertices are high-degree vertices or the possible exceptional degree-four vertex.

The generator tries 8, 9 and 10 active vertices, all even degree lists summing to 48 with at least four high degrees, and both possibilities for the exceptional vertex when a degree-four vertex exists. It partitions the remaining low vertices into groups, attaches each group to every possible choice of its neighbors, and fills the remaining edges among the other vertices to meet their degrees. Up to relabeling this gives four graphs, on 8, 9, 9 and 10 points. One is ruled out locally and two admit exterior completions. All 98,688 exterior completions after symmetry reduction passed the direct connectivity checks. [Degree enumeration](check_steiner_twodoubles15.py) · [Exterior checker](steiner_exteriors15.cpp)

For twelve leave edges, the same 95 nondecomposable charts yield 1,180 residual graphs. For fifteen leave edges, 45 incidences with twenty single triples require at least five wholly contained triangles. Removing one leaves a nondecomposable twelve-edge chart, so adding a triangle in all placements and retaining the graphs with at least five triangles covers the case. There are 173 leave classes and four residual classes. While choosing the singles that use two leave edges, group the possible wedges by their third edge. At most one wedge from any group can be used, because that outside pair belongs to just one single. This grouping exhausts the same choices as selecting wedges individually. [Leave generator](check_steiner_sixteen15.py)

For nine leave edges the eight nondecomposable charts at h = 19 still exhaust the possibilities. With twenty singles, the generator records the choices of triples using at least two leave edges and fills the single and double families simultaneously with eleven doubles. The resulting 297,946 graph representatives agree row for row with a separate enumeration of the initial triple choices. [Seed generator](check_steiner_sixteen15.py) · [Completion search](sixcycle16.cpp)

| Leave edges | Residual classes | Classes with local options and exterior lines | Exterior completions checked after symmetry pruning |
| ---: | ---: | ---: | ---: |
| 9 | 297,946 | 207,969 | 3,742,870 |
| 12 | 1,180 | 1,070 | 165,245 |
| 15 | 4 | 2 | 2,272 |
| 18 | 4 | 2 | 98,688 |

Every exterior completion in the table passed the ten-edge check. The table accounts for 4,009,075 completions after symmetry pruning. Therefore, with exactly twenty singly closed triples, a counterexample must have a six-cycle leave.

There is an additional consistency condition for constructing local colorings. A single chooses its unique closing vertex, and a double chooses its unique nonclosing vertex. On a shared pair ab each chosen vertex has one of three roles: a, b, or the third point of its own triple. The two choices must have the same role. Indeed, the coloring must use each of the three occurrences for ab exactly once: a color on the edge ab, color a at b, and color b at a. The single supplies precisely the occurrence omitted by the double. Along any connected component of singles and doubles linked by shared outside pairs, a single initial choice therefore determines all the others. The exterior checks above allow the larger collection of residual graphs before imposing this condition.

**A restriction within the six-cycle.** Write w for the number of marked centers and k for the number of singles lying entirely on the six cycle vertices and using exactly one cycle edge. Each of these k triples uses a different cycle diameter. For the edge 01, for example, the only possible third points on the cycle are 3 and 4, and each choice gives a diameter. No outside pair can belong to two singles. Thus k ≤ 3.

Of the 18 − 2w singles using exactly one cycle edge, the other 18 − 2w − k have their third point off the cycle. Each needs two distinct pairs crossing from the cycle to its complement. Every such pair used by a single lies in a double, and each of the h − 6 doubles contains at most two crossing pairs. Consequently

    18 − 2w − k ≤ h − 6,     hence     h + 2w ≥ 21.

At h = 20 a six-cycle without a marked center is therefore impossible. Running the generator without this inequality also gave zero residual classes for the empty mask. A counterexample at this boundary would need at least one single made of three consecutive cycle vertices. With just one such single it would need at least two of the three diameters for the internal one-edge singles.

**Exactly one marked center.** All six choices of the center are equivalent under rotation. Mask 1 has one two-edge single, sixteen one-edge singles, three zero-edge singles and fourteen doubles. During simultaneous completion, count the crossing pairs already present on each side that the opposite side must still cover. Each remaining triangle on that opposite side can supply at most two crossing pairs. Using this bound and repeating the search without it produced identical lists of 85,711 canonical 48-edge residual graphs. Local deductions ruled out 147. Exactly 29,489 had local options and an exterior completion, giving 116,664 exterior completions after isolated-point symmetry reduction.

For 557 completions the checker branched on local matching choices. In this branch, retain layouts that connect the matchings already chosen. Select a retained layout with the fewest compatible remaining matching choices that disconnect it. Directly verify connectivity for the selected matchings and for every compatible choice credited as passing. Any tuple for which this layout fails must include at least one of the disconnecting choices. Recurse on each such choice, marking its residual edges as occupied and discarding layouts it disconnects. Each child fixes a previously unfixed color. A color with no compatible matching rules out that branch, and exhausting the layout bank raises an error. All branches passed. Thus a counterexample at h = 20 requires **at least two** marked centers. [Six-cycle generator](sixcycle16.cpp) · [Witness checker](steiner_exteriors15.cpp)

**Two marked centers.** Rotating and reflecting the six-cycle puts the centers at positions (0,1), (0,2) or (0,3), giving masks 3, 5 and 9. Fourteen singles use one cycle edge, four singles use no cycle edges, and fourteen doubles cover the outside pairs. If k of the one-edge singles lie entirely on the cycle and m zero-edge singles meet both sides, the number of crossing pairs is 2(14 − k + m). Thus exactly k − m doubles lie wholly on one side and 0 ≤ m ≤ k ≤ 3.

During the one-edge search, outside points with identical assignments for the cycle edges processed so far may exchange labels. For the current edge choose an initial segment within each such group. Equivalently, order the outside points by their incidence vectors, with a used point first at the earliest differing cycle edge. This preserves every completion up to permutation of the outside points. An independent prefix check kept all six cycle labels fixed, sorted the outside neighbor masks and compared the complete lists before and after this reduction. In the three cases the lists agreed on 7,157, 11,084 and 10,039 distinct pair graphs respectively. In the simultaneous completion search, a vertex with r outstanding incident pairs needs at least ⌈r/2⌉ more triangle visits. Their sum cannot exceed three times the remaining number of triangles on that side. [Generator](sixcycle16.cpp)

The completed residual graphs, up to relabeling within each mask, number 769,822 for adjacent centers, 1,145,843 for centers at distance two and 629,175 for opposite centers. Their union contains **2,063,782 distinct graphs**. The exterior checker ruled out 8,253 locally and found both local options and exterior lines for 624,666 graphs. All **2,519,075** exterior completions after symmetry reduction passed the ten-edge connectivity check; 2,071 required branching on local matching choices. Consequently a counterexample at h = 20 must have at least **three** marked centers. At exactly three centers the cyclic gaps must be (1,1,4), (1,2,3) or (2,2,2), up to rotation and reflection. [Connectivity checker](steiner_exteriors15.cpp)

**Three marked centers.** Up to rotation and reflection, the triples of centers have cyclic gaps (1,1,4), (1,2,3) or (2,2,2). Each case has three singles covering two cycle edges, twelve covering one and five covering none. The fourteen doubles still give 48 residual edges together with the six-cycle.

| Cyclic gaps | Mask | Residual graph classes |
| --- | ---: | ---: |
| (1,1,4) | 7 | 2,775,968 |
| (1,2,3) | 11 | 8,845,768 |
| (2,2,2) | 21 | 3,370,990 |

The union contains **12,187,283 distinct graphs**. Local deductions excluded 89,237, and 3,168,450 admitted both local options and exterior lines. The checker verified all **12,752,164 exterior completions** after isolated-point symmetry reduction, with 2,431 requiring branching on local choices. The disjoint input batches concatenated to the exact sorted union used for the count. Hence a counterexample with twenty singles needs at least **four marked centers**. For exactly four centers, the two unmarked vertices have cycle distance 1, 2 or 3. [Generator](sixcycle16.cpp) · [Connectivity checker](steiner_exteriors15.cpp)

The enumeration also admits a symmetry reduction after all one-edge singles have been chosen. At that point each occupied outside pair has at least one cycle endpoint. A rotation or reflection fixes the leave as a set, and the sorted cycle-neighbor masks of the outside vertices specify all their incidences up to permutation. Keep the six labeled cycle rows as well and select the least combined record over the twelve cycle symmetries. Within a mask the remaining slot counts are fixed. All chosen singles meet the leave, so none can equal any future double. Identical records therefore give identical possible residual completions up to relabeling. The counts above were verified without this reduction; the reduced generator reproduced the full representative list for mask 21 and earlier masks 1 and 9.

### Four marked centers and the size of the residual graph

With four marked centers there are ten one-edge singles and six zero-edge singles. A marked center uses the short diagonal between its two neighbors. Only the two short diagonals belonging to the unmarked centers remain available. An internal one-edge single uses one short diagonal and one diameter, so there are at most two such singles. No zero-edge single is wholly on the cycle: it would need the three short diagonals of an alternating triple. For opposite unmarked centers even two internal one-edge singles are impossible. Label the unmarked centers 0 and 3. The available short diagonals are 15 and 24. Using both with distinct diameters forces the pair of triples 124 and 125, or the pair 145 and 245. In the first case cycle edge 12 would lie in four singles, two wedges and two one-edge singles. In the second case the same contradiction occurs on edge 45.

**Three isolated points.** This exclusion applies to every pattern of centers at h = 20 with a six-cycle leave. Write G for the residual graph, the union of the leave and the pairs of the fourteen doubles. Its 48 edges require at least eleven active points. The complementary 57 edges must decompose into nineteen exterior triangles. With eleven active points the cut to the other four contains 44 edges, more than the 38 that nineteen triangles can cover. With twelve active points A and three isolated points U, the cut contains 36 edges, so exactly eighteen exterior triangles meet both sides and exactly one lies wholly on one side.

If U is that triangle, each isolated point pairs all twelve active points into a perfect matching. The three matchings are edge-disjoint. The union of the first two consists of even cycles of length at least four. Try every partition of twelve into such cycle lengths and every third matching disjoint from those cycles. Removing the matching edges from the complete graph on A gives 89 residual classes.

Otherwise each pair in U lies on a mixed triangle with an active point. The three active points so obtained are distinct, since repeating one would reuse an edge to U. Each isolated point now pairs ten active points in a matching, omitting the two points already paired with it on the mixed triangles containing two isolates. The first two matchings have one common omission and distinct other omissions. Their union on the other eleven vertices is an alternating path between those two distinct omissions, together with even cycles of length at least four. The path has an even number of edges since the missing colors at its ends differ. The third matching omits precisely the two ends of this path. Enumerate these cycle and path sizes, add the third matching, then remove the three edges of any still available triangle on A for the unique wholly active exterior triangle. This gives 3,956 residual classes.

The union of the two lists has **3,979 classes**. The checker excluded 60 locally and verified all **18,651** exterior completions after symmetry pruning, with 1,408 requiring branching on local choices. The enumeration covers every permitted exterior decomposition before imposing the extra single- and double-triple requirements. Thus a counterexample at this boundary must use **13, 14 or 15 active vertices** in G. [Residual generator](check_steiner_three_isolates20.py) · [Connectivity checker](steiner_exteriors15.cpp)

### Thirteen active points and two isolates

Write A for the thirteen active points and u,v for the two isolates of the residual graph. The exterior triangle on uv has a unique third point p in A. At u the remaining twelve points of A form a perfect matching, and likewise at v. These matchings are edge-disjoint. Their union is a collection of alternating even cycles on A minus p, each of length at least four. The only cycle-length lists are 12, 8+4, 6+6 and 4+4+4. This accounts for thirteen of the nineteen exterior triangles. The other six lie wholly in A.

Let S be the union of these six triangles. Their eighteen distinct pairs require at least seven points. When |S| = 7 the three unused pairs within S form a triangle: all seven unused degrees are even. When |S| = 8 the ten unused pairs have odd degrees, at most five since every support point lies on at least one triangle. In both cases every alternating-cycle edge within S must be unused by the triangles.

For each cycle-length list, choose the support S up to rotations and reflections of the cycles and exchanges of cycles of equal length, keeping track of whether p belongs to S. Enumerate the unused pairs within S, forcing the cycle edges and fixing the remaining choices at each vertex in increasing order. Require a positive even covered degree at every support point and a triangle decomposition of the eighteen covered pairs. Remove the cycle edges and the covered pairs from the complete graph on A. Every actual residual graph for either support size occurs in this enumeration. A second implementation constructed the seven-point case by choosing the missing triangle explicitly and the eight-point case by completing the odd degrees.

| Support of the six exterior triangles in A | Residual classes up to relabeling |
| --- | ---: |
| Seven points | 69 |
| Eight points | 32,362 |
| Union | 32,368 |

The same residual graph may have more than one exterior decomposition. Across the union, local deductions excluded 5,703 graphs. The other 26,665 admitted exterior completions. All **234,421** completions after symmetry reduction passed the ten-edge witness check, including 191 requiring branching on local matching choices. Thus any counterexample on thirteen active points requires the six wholly active exterior triangles to cover **at least nine points**. This restriction applies to all center patterns. [Residual enumeration](check_steiner_thirteen_active20.py) · [Witness checker](steiner_exteriors15.cpp)

#### Nine-point support

Suppose the six exterior triangles in A together use exactly nine points. For the four cycle types above, respectively, the nine-point supports have 41, 35, 18 and 11 orbits. For each representative, start with the complete graph on A and remove the alternating-cycle edges. List the 84 triples on the support in a fixed order. Choose six in increasing order, removing their edges as they are chosen. A triple is eligible if all three of its edges are still present. Retain the result precisely when the six triples cover the whole support. Every eligible family appears once for this fixed labeled support, since sorting its six triples gives its unique search path.

Across the 105 representatives the generator found 8,818,928 families. Their residual graphs fall into **1,292,698** classes up to vertex relabeling. Local deductions excluded 295,165 classes. The other 997,533 admitted exterior completions. All **6,771,245** completions visited after symmetry reduction passed the ten-edge witness check, including 1,647 that required branching on matching choices. Together with the seven- and eight-point checks, this proves that a counterexample with thirteen active points must have **at least ten points** in the union of its six wholly active exterior triangles. The checks impose no restriction on the multiplicities of the nine points or on the positions of the marked centers. [Support representatives](check_steiner_thirteen_active20.py) · [Triangle enumeration](steiner_nine_support20.cpp) · [Witness checker](steiner_exteriors15.cpp)

#### Ten-point support

For ten support points the same four cycle types give 18, 19, 10 and 7 orbits. This can also be checked by taking the complement of each representative in A and applying cycle rotations, reflections and exchanges of equal cycles. For each cycle type these orbits partition all 286 triples of omitted points. For each of the 54 representatives the search chooses six pair-disjoint triangles from the 120 triples on the support, avoiding the alternating-cycle edges and requiring that their union contain all ten points.

The search found **88,464,251** triangle families across the representatives. As a cross-check, process the support vertices in order. At each vertex choose a matching of its available later neighbors, one edge for each triangle with that vertex as its least element. Delete the chosen matching edges before processing the next vertex, and require every vertex to occur and exactly six triangles to be chosen. This second count agreed for each representative.

Up to relabeling there were **11,012,357** residual graphs. Local deductions excluded 3,877,195. For the remaining 7,135,162, the checker verified ten-edge witnesses for all **38,513,781** exterior completions visited after symmetry reduction. Of these, 3,317 required branching on matching choices. Thus for a counterexample with twenty singly closed triples and thirteen active vertices, the six wholly active exterior triangles must together cover **at least eleven points**. [Triangle enumeration](steiner_nine_support20.cpp) · [Witness checker](steiner_exteriors15.cpp)

#### Supports of eleven to thirteen points

In any candidate residual graph G every edge has at least two distinct common neighbors. A leave edge lies in three distinct single triples. An edge of a double triple lies both in that double and in a different single. Each of these triples lies entirely in G, because a pair on an exterior triangle has already used all three occurrences. Thus the generator can discard graphs that fail the common-neighbor test before identifying isomorphic graphs. It also discards any graph with a new isolate among the thirteen designated active points.

For each of the three support sizes we again choose the six edge-disjoint triangles in a fixed order. Their union must equal the chosen support. For the cycle types 12, 8+4, 6+6 and 4+4+4 the orbit counts are respectively (7, 9, 5, 4) for eleven points, (2, 3, 2, 2) for twelve and (1, 1, 1, 1) for thirteen.

The independent enumeration by least vertex described for ten points reproduced the triangle-family count for every support representative before the common-neighbor test. The remaining columns count canonical graphs and their exterior completions separately at each support size. A graph can occur at more than one size.

| Support size | Triangle families | Residual classes after the test | Excluded locally | Admit completions | Completions checked | Required branching |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 11 | 415,842,598 | 7,812,373 | 1,239,919 | 6,572,454 | 27,835,318 | 146 |
| 12 | 592,458,356 | 5,783,693 | 1,285,365 | 4,498,328 | 14,130,092 | 22 |
| 13 | 891,109,396 | 1,319,279 | 404,917 | 914,362 | 2,192,587 | 0 |

All completions passed the ten-edge witness check. The six triangles contain eighteen distinct pairs and therefore use at least seven points. The support checks from seven through thirteen exhaust all possibilities on thirteen active vertices. Consequently **a counterexample on K₁₅ with exactly twenty singly closed triples must have fourteen or fifteen active vertices**. [Support representatives](check_steiner_thirteen_active20.py) · [Residual generator](steiner_nine_support20.cpp) · [Connectivity checker](steiner_exteriors15.cpp)

With fourteen active vertices A there is one isolate u. The seven exterior triangles through u pair up A in a perfect matching. The other twelve exterior triangles lie in A, avoid the matching edges and use 36 distinct pairs. They must cover at least ten points. On nine points their 36 pairs would exhaust every pair, whereas a matching of seven pairs allows at most seven points with no matched pair among them.

### Fourteen active points and the cut bound

Every cut of the residual graph G has at most **32 crossing edges** at this boundary. Give each single triple weight one and each double triple weight two. Each residual pair has total weight three, and all pairs of these triples are residual. A triangle contributes at most two crossing edges. For a cut of size b this gives

    3b ≤ 2(20 + 2 · 14) = 96.

Let S be the union of the twelve wholly active exterior triangles and T the other active vertices. Each point of T has residual degree twelve, since the only missing neighbor among the other thirteen active points is its partner in the exterior matching. If S has ten points, T has four. The cut around T has size at least 4 · 12 − 2 · 6 = 36. This excludes ten points.

For eleven support points, T has three points. Its induced graph is a triangle or a two-edge path, according as the exterior matching has zero or one edge within T. The cut then has size 30 or 32. Respectively three or one support points have a matching partner in T. After relabeling, this fixes every edge of G incident to T. When there are three partners across the cut they can be permuted together with their corresponding points of T.

It remains to generate the graph H induced by S. For a support vertex v let r be its number of neighbors in T (two or three) and d its degree in H. The residual degree d+r is even and at least four. Indeed the complement consists of edge-disjoint triangles, and every residual edge has at least two distinct common neighbors, as proved above. Moving v across the cut changes its size from b to b+d−r, so d ≤ r+32−b. The sum of the degrees in H is twice the number of its edges, which is 48 minus the cut size and the number of edges in T.

Enumerate these degree lists in increasing order within each of the two groups defined by r. Complete the rows of H one at a time, choosing all subsets of later vertices that give the required row degree and respect their remaining capacities. After each row, identify partial graphs only under permutations preserving r, the target degrees, and the set of completed vertices. Such permutations extend over T and preserve all possible subsequent completions. Restore the edges through T, apply the two-common-neighbor test, and identify isomorphic residual graphs. The generator allows every genuine coloring. Reversing the degree order within each group produced the same two canonical graph lists.

| Cut size | Candidate residual classes |
| ---: | ---: |
| 30 | 31,774 |
| 32 | 232 |

Their union contains **32,006** classes. Local deductions ruled out 15,340. A further 767 admitted no exterior completion after the local checks. For the other 15,899 graphs, all **634,952** exterior completions after symmetry reduction passed the ten-edge check, including 576 requiring branching on matching choices. Thus at twenty singly closed triples and fourteen active vertices the twelve wholly active exterior triangles in a counterexample must cover **at least twelve points**. [Graph generator](steiner_fourteen_support11.cpp) · [Witness checker](steiner_exteriors15.cpp)

#### Twelve support points among fourteen active vertices

Let x and y be the two active vertices outside S. If the exterior matching pairs them together, both have all twelve support points as residual neighbors and the cut has size 24. Otherwise their matching partners are two different support points. The residual graph then contains xy, each of x and y has eleven neighbors in S, and the cut has size 22. These two possibilities determine all edges incident to x or y up to relabeling.

The induced graph H on S has 24 edges in the first case and 25 in the second, since the full residual graph has 48 edges. At each support point v, one incident pair is used by the exterior matching and at least two more by a wholly active exterior triangle. Thus its residual degree is at most ten. The minimum remains four and the degree is even. If r is the number of neighbors of v outside S and d its degree in H, the degree-list enumeration above therefore uses 4 ≤ d+r ≤ 10.

After completing each row, the generator applies Havel–Hakimi to the remaining degree demands. All edges still to be chosen join two later vertices, so every genuine completion passes this test.

For any subset U of S, moving U to the shore containing x and y gives a cut of size

    b + ∑_{v in U} (d(v) − r(v)) − 2|E(H[U])|,

where b is 22 or 24. Reject a graph if any such cut exceeds 32. A vertex whose addition gives a nonpositive gain at a partial subset can be skipped in that branch: its gain can only decrease when other vertices are added. An inclusion-minimal violating subset therefore has positive gain at every step of its construction. After this test the generator restores x and y and checks the two-common-neighbor condition on every residual edge.

A second enumeration deletes a vertex of maximum degree k from H. The remaining eleven-point graph has |E(H)|−k edges, maximum degree at most k and minimum degree at least one. Enumerate these graphs up to relabeling. When b=24 all degrees in H are even, so the deleted vertex must be joined to exactly the odd-degree vertices of the smaller graph. When b=22, exactly the two support partners of x and y have odd degree in H. Try each possible pair of odd-degree vertices of H, including the deleted point in the pair precisely when k is odd. The neighbors to restore are the symmetric difference of the smaller graph's odd-degree set and the designated odd-degree set on its remaining vertices. Require exactly k neighbors. This covers k=4,6,8 for b=24 and k=5 through 9 for b=22. The cross-check used geng 2.8.9 on eleven points and tested cuts by direct subset enumeration. For each cut size the sorted list of canonical graphs agreed byte for byte with the row generator. [nauty and Traces](https://pallini.di.uniroma1.it/)

| Cut size | Residual classes | Ruled out locally | Admit exterior completions | Completions checked | Required branching |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 22 | 8,421,606 | 2,958,460 | 4,041,026 | 44,287,557 | 8 |
| 24 | 290,494 | 165,425 | 118,045 | 6,750,917 | 0 |

The two lists are disjoint: x and y are the only degree-twelve vertices, and their adjacency distinguishes the two cuts. Across both lists, all **51,038,474** exterior completions visited after symmetry reduction passed the ten-edge witness check. The remaining classes in each row had local options but no exterior completion after the deductions. For a counterexample on fourteen active vertices at h = 20, the twelve wholly active exterior triangles must therefore cover **thirteen or fourteen points**. In particular at most one of the fourteen active vertices can have residual degree twelve. [Residual enumeration](steiner_fourteen_support11.cpp) · [Witness checker](steiner_exteriors15.cpp)

#### Thirteen support points and vertices of degree ten

Let z be the unique active point outside the union of the twelve wholly active exterior triangles. It has residual degree twelve. A support point on exactly j of these triangles has degree 12−2j, after removing its matching edge and two incident edges for each triangle. The minimum active degree is four, so 1 ≤ j ≤ 4. If k points have degree ten, the 36 triangle incidences satisfy 36 ≤ k + 4(13−k), hence k ≤ 5.

**Five degree-ten points are impossible.** Pick z and any four of the five. Their degree sum is 52. The cut bound 32 forces at least ten internal edges, so the five points form a clique and their cut has size 32. Varying the omitted point gives a clique on z and all five degree-ten points. Its cut also has size 32, since its degree sum is 62 and it contains fifteen edges. Among the remaining eight active points there is exactly one edge ab, since 48−32−15 = 1. At a cut of size 32 every single and double triple crosses the cut: their total weight is 48 and the weighted crossing count is 96. Any single or double through ab must therefore have its third vertex in the six-point clique. For each of its five degree-ten points there is also a size-32 cut putting that point on the same side as a and b, which forbids it as the third vertex. Only z remains, whereas ab needs at least two distinct third vertices.

**Exactly four or three degree-ten points.** Use z and all the degree-ten points as one shore, called the core. With four such points the preceding degree-sum argument forces a five-clique. With three, the core has degree sum 42 and at least five of its six possible edges. The sole missing pair, if present, either touches z or joins two degree-ten points. This gives the following exhaustive cases.

| Degree-ten points | Missing pair in the core | Cut | Incidence patterns up to symmetry | Candidate graph classes |
| ---: | --- | ---: | ---: | ---: |
| 4 | None | 32 | 394 | 53,493 |
| 3 | Touches z | 32 | 19 | 289,620 |
| 3 | Joins two degree-ten points | 32 | 55 | 664,438 |
| 3 | None | 30 | 57 | 3,471,004 |

For each core vertex, choose the missing edges to the opposite shore to reach its prescribed degree. Sorting the opposite vertices' incidence masks after each choice identifies permutations of those vertices. Finally identify core permutations that preserve the degrees and the missing pair. Complete the graph on the opposite shore row by row to reach 48 edges in total. Its vertices must have even residual degree d between four and eight. If such a vertex has c core neighbors, moving it into the core changes the cut by d−2c, so the new cut must still be at most 32. Unprocessed vertices with identical partial rows are interchangeable. At a size-32 cut each opposite-shore edge needs at least two common neighbors in the core.

For a size-30 cut the total weight of triples contained in either shore is exactly three, since each crossing triple contributes two crossing incidences and 3 · 30 = 90. An opposite-shore edge with zero or one common core neighbor requires at least three or one units, respectively, of internal triangle weight through it. Sum these lower bounds over such edges and discard a sum above nine, since each internal triangle contributes to three edges. Also consider an opposite-shore vertex with d > 2c. Moving it into the core yields a size-32 cut by parity. Every originally internal triple must therefore contain this vertex and lie on its original shore. If there are two such vertices they must be adjacent. Three would require all three units of weight on the same triple, whose maximum weight is two. These deductions and the two-common-neighbor condition are necessary for every genuine coloring. [Incidence enumeration](check_steiner_high_support13.py) · [Graph completion](steiner_high_support13.cpp)

The four lists contain **4,478,555** distinct canonical residual graphs in total. Local deductions excluded 1,425,500. Exactly 2,138,610 admitted local matchings and exterior completions. All **20,689,342** exterior completions visited after symmetry reduction passed the ten-edge connectivity check. Thus **at most two support vertices can belong to just one of the twelve triangles** in a counterexample with thirteen support points and fourteen active vertices. [Witness checker](steiner_exteriors15.cpp)

For the next case of exactly two such vertices, write nⱼ for the number lying on exactly j triangles. Counting vertices and incidences gives (n₁,n₂,n₃,n₄) = (2,t,10−2t,t+1) with 0 ≤ t ≤ 5.

#### Two vertices of degree ten on thirteen support points

For a fixed t, the residual graph on the fourteen active points has one vertex z of degree twelve, two of degree ten, t of degree eight, 10−2t of degree six and t+1 of degree four. Among the thirteen other points, z misses exactly its exterior matching partner p. Choose the degree of p from each distinct degree in the profile. Delete z, retain the degree of p, and reduce every other degree by one. This leaves 36 edges on thirteen points. The graph generator completes its rows and checks remaining degrees as in the twelve-point case. The vertex p has its own label class. Other support vertices are interchangeable within a target degree class. Once an entire class is processed, its vertices cannot be exchanged with a later class, so the search can complete each surviving prefix separately. Restoring z gives every possible residual graph for this profile up to relabeling.

There is a useful local test at a degree-four vertex v. If v were on the six-cycle leave, two incident pairs would each have to occur in three singles, and its other two pairs would each occur in one single. This would give four singles through v, by counting incident pairs. But at most one single can use both leave pairs, so at least five different singles would be needed. Hence v lies off the leave. Its four neighbors are paired once by the doubles through v and once by the singles. The two perfect matchings share no edge, since the same triangle cannot be both a single and a double. Their union is a four-cycle in the graph induced by the neighbors. The generator checks this condition, at least two common neighbors for each residual edge, and the upper bound 32 for every cut.

For t=0 and t=5 a second enumeration reproduced both canonical graph lists byte for byte. Delete z and the two degree-ten vertices. If those three span e edges, the remaining eleven-point graph has 16+e edges, where e is 1, 2 or 3 because z misses only one active neighbor. Enumerate the eleven-point graphs with these edge counts and degrees from one to eight using geng. For t=5, a remaining degree at most four identifies a vertex of original degree four, and a remaining degree at least five identifies original degree eight. Require five of the latter. For t=0, try every choice of the unique degree-four point among the eleven and give the other ten target degree six. In either case the difference between a vertex’s target and remaining degrees gives its cross degree. Try all internal graphs on the three deleted vertices up to exchange of the degree-ten pair. Restore all cross edges meeting the prescribed degrees. This cross-check tested the degree-four condition by counting distinct perfect matchings and the cut bound by enumerating all cuts with one fixed vertex on a chosen side. [nauty and Traces](https://pallini.di.uniroma1.it/)

| t | Support multiplicities (n₁,n₂,n₃,n₄) | Residual classes | Excluded locally | Admit completions | Completions checked | Required branching |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 0 | (2,0,10,1) | 537,622 | 236,130 | 93,043 | 401,576 | 0 |
| 1 | (2,1,8,2) | 7,466,977 | 2,865,630 | 1,792,523 | 9,156,865 | 0 |
| 2 | (2,2,6,3) | 20,182,101 | 6,577,561 | 6,591,727 | 39,220,655 | 0 |
| 3 | (2,3,4,4) | 14,626,297 | 3,995,456 | 6,245,784 | 43,290,169 | 0 |
| 4 | (2,4,2,5) | 2,669,890 | 625,243 | 1,421,552 | 11,696,189 | 0 |
| 5 | (2,5,0,6) | 59,446 | 12,461 | 37,549 | 380,378 | 0 |

Every exterior completion counted in the table passed the ten-edge connectivity check after symmetry reduction. The remaining classes in each row had local matching options but no exterior completion after the deductions. This excludes all six profiles for two degree-ten vertices. Thus on thirteen support points at most one can occur in just one of the twelve triangles in a counterexample. [Degree-profile enumeration](steiner_fourteen_support11.cpp) · [Witness checker](steiner_exteriors15.cpp)

## Consequence for K₁₆

Deleting any vertex from a K₁₆ counterexample gives a K₁₅ counterexample. A ten-edge witness after deletion still connects each color when the vertex returns as a leaf of that color. At each deleted vertex at least twenty triples must therefore be singly closed. Restoring the vertex gives a four-set closed by the same colors. Counting each singly closed four-set at its four vertices gives at least **16 · 20 / 4 = 80**.

At equality every deletion has h = 20 and a six-cycle leave. Thus each root has d = 20 − 6 = 14 doubles and t = (105 − 20 − 2 · 14)/3 = 19 triples closed by three colors. Counting each four-set at its four roots gives exactly **56 doubly closed** and **76 triply closed** four-sets on sixteen vertices.

At equality, the pairs lying in seven triply closed four-sets form a matching, so there are at most eight such pairs. Indeed, fix a root v and another vertex u. Each triply closed four-set containing both gives an exterior triangle through u after deleting v. Such triangles use disjoint pairs of the other fourteen vertices. There are seven exactly when they cover all fourteen, equivalently when u is isolated in the residual graph at v. The fourteen-active-vertex lower bound allows at most one such u for each v.

Take as faces the triples contained in no four-set closed by two or more colors. At each vertex v the link of these faces consists precisely of the leave pairs after deleting v, so it is a six-cycle. Every vertex belongs to six faces and every edge of the resulting complex belongs to two. There are exactly 32 faces and 48 edges on the sixteen vertices. Each connected component is a closed triangulated surface of Euler characteristic zero, since within that component E = 3V and F = 2V.

The six-cycle cases at different roots are linked. For each of the 48 surface edges uv, take the union of its two incident faces. These 48 four-sets are distinct: any three triangular faces on four vertices would give a triangle in the six-cycle link of their common vertex. Each four-set containing two faces occurs exactly once in this list, indexed by the edge that the faces share.

Let D count the listed four-sets closed by a color. Any four-set containing a face is closed by at most one color by the definition of a face. Each face abc belongs to exactly three singly closed four-sets. For each of its three edges the matching of that edge pairs the remaining vertex with a unique fourth point. These three matches have different colors and give different four-sets, and every color closing a four-set containing abc must pair two of a,b,c. There are therefore 96 incidences between faces and singly closed four-sets. Among the 80 singly closed four-sets, the numbers containing two, one and zero faces are D, 96 − 2D and D − 16. In particular D ≥ 16.

At root v a marked center u corresponds precisely to a singly closed four-set containing both faces through the edge vu. Thus the number of marked centers at v is its degree in the graph formed by these D edges. The sum over the sixteen roots is 2D ≥ 32. The three-center check forces degree at least four at every vertex of the graph formed by these D edges. Thus D ≥ 32, and at least 16 singly closed four-sets contain no face. If D = 32 every deletion has exactly four marked centers. The remaining surface edges then form a spanning disjoint union of cycles, since every vertex has exactly two unmarked incident edges.

There is a further constraint in this last case. Around a vertex, count transitions between marked and unmarked incident edges in their cyclic order. A triangular face contributes zero transitions if its three edges have the same mark and two otherwise. A vertex with two adjacent unmarked edges contributes two transitions, and every other vertex contributes four. If A vertices have adjacent unmarked edges, there are 64 − 2A transitions, hence exactly A of the 32 faces have all three edge marks equal.

## Catalog and earlier distance-fifteen check

The catalog contains 80 systems. The Python checker verifies that every pair lies on a unique line. To distinguish systems it fixes two vertices a,b, removes the line through them, and records the cycle lengths of the union of their matchings on the remaining twelve vertices. For each a it sorts these records over b, then sorts the fifteen resulting records. This invariant takes 80 distinct values. Completeness uses the established classification into 80 isomorphism classes. Simultaneous relabeling of vertices and their missing colors preserves edge distance and connectivity. [Classification](https://doi.org/10.1002/jcd.21906) · [Catalog](steiner15-systems.txt) · [Invariant checker](check_steiner15_catalog.py)

For a fixed base system a changed color loses at least two of its seven edges, since its old and new matchings cover the same fourteen vertices. The number of changed edges equals the sum, over colors, of the numbers of new edges in their matchings. Changing just one color is impossible because the retained classes determine the remaining edges. Thus any nonidentity recoloring within distance fifteen changes between two and seven colors.

For each such set of k colors the checker holds the other colors fixed. Within the union of the k original classes it enumerates matchings for each named color, leaving its named vertex unmatched. It pairs the least remaining vertex with each available neighbor. Every changed color contributes at least two new edges, so a single color may contribute at most 15 − 2(k − 1). The checker combines edge-disjoint matchings within the total budget. Every complete tuple covers the original union since it has exactly 7k distinct edges. Each actual recoloring is visited once for its base system.

For each base system the checker generates 64 partitions into five triples that connect all its original colors. For every candidate matching it then tests connectivity directly after contracting each triple to one vertex. Each matching receives a 64-bit mask of successful partitions. At each complete tuple the masks of all its changed matchings must have a common bit. The corresponding partition also works for the retained classes and supplies two tree edges per triple. The choice of the 64 partitions affects which witnesses are found. Coverage of recolorings is exhaustive, and failure to find a common bit aborts the check.

At radius fifteen the check passed for 129,842,019 nonidentity recolorings across the 80 catalog systems and 1,309,440 palettes. At radius fourteen the check passed for all 54,037,210 nonidentity recolorings counted across bases, over 1,309,440 choices of a base and a set of colors. The radius-twelve regression run reproduced the previous count of 11,376,404 nonidentity recolorings over 794,640 choices of a base and a set of colors. At radius thirteen the same choices gave 17,123,724 recolorings. Independently for each base, the number at distance four is checked against the number of alternating squares on ordinary vertices: the only possible change at distance four exchanges the two colors of one such square. [Enumeration and connectivity checker](steiner_distance15.cpp)

Run from the repository root with Python 3 and a C++17 compiler.

```sh
python3 check_steiner15_catalog.py
python3 check_steiner_hexagon15.py
python3 check_steiner_leaves15.py
c++ -O3 -std=c++17 steiner_distance15.cpp -o /tmp/wild-steiner-distance15
/tmp/wild-steiner-distance15 steiner15-systems.txt
python3 check_steiner_fourteen15.py /tmp/wild-redraw14.txt
/tmp/wild-steiner-distance15 steiner15-systems.txt /tmp/wild-redraw14.txt
python3 check_steiner_exterior15.py
python3 check_steiner_fifteen15.py /tmp/wild-redraw15.txt
/tmp/wild-steiner-distance15 steiner15-systems.txt /tmp/wild-redraw15.txt
python3 check_steiner_sixcycle15.py /tmp/wild-sixcycle15.txt
c++ -O3 -std=c++17 steiner_exteriors15.cpp -o /tmp/wild-exteriors15
/tmp/wild-exteriors15 /tmp/wild-sixcycle15.txt
/tmp/wild-steiner-distance15 steiner15-systems.txt --stability
c++ -O3 -std=c++17 sixcycle16.cpp -o /tmp/wild-sixcycle16
/tmp/wild-sixcycle16 /tmp/wild-sixcycle16-raw.txt
python3 check_steiner_sixteen15.py --six-cycles /tmp/wild-sixcycle16-raw.txt /tmp/wild-residual16.txt
/tmp/wild-exteriors15 /tmp/wild-residual16.txt
/tmp/wild-sixcycle16 /tmp/wild-sixcycle17-raw.txt 17
python3 check_steiner_sixteen15.py --singles 17 --six-cycles /tmp/wild-sixcycle17-raw.txt /tmp/wild-residual17.txt
/tmp/wild-exteriors15 /tmp/wild-residual17.txt --isolate-symmetry
/tmp/wild-sixcycle16 /tmp/wild-sixcycle18-classes.txt 18
python3 check_steiner_sixteen15.py --singles 18 --six-cycles /tmp/wild-sixcycle18-classes.txt /tmp/wild-residual18.txt
/tmp/wild-exteriors15 /tmp/wild-residual18.txt --isolate-symmetry
python3 check_steiner_sixteen15.py --nineteen-large-leaves /tmp/wild-large19.txt
/tmp/wild-exteriors15 /tmp/wild-large19.txt --isolate-symmetry
python3 check_steiner_sixteen15.py --export-nine-edge-seeds 19 /tmp/wild-seeds19.txt
/tmp/wild-sixcycle16 /tmp/wild-nine19.txt 19 /tmp/wild-seeds19.txt
/tmp/wild-exteriors15 /tmp/wild-nine19.txt --isolate-symmetry
python3 check_steiner_hexagon19.py /tmp/wild-sixcycle16 /tmp/wild-hexagon19.txt --jobs 4
/tmp/wild-exteriors15 /tmp/wild-hexagon19.txt --proper-symmetry
python3 check_steiner_twodoubles15.py /tmp/wild-twodoubles20.txt
/tmp/wild-exteriors15 /tmp/wild-twodoubles20.txt --proper-symmetry
python3 check_steiner_sixteen15.py --twenty-large-leaves /tmp/wild-large20.txt
/tmp/wild-exteriors15 /tmp/wild-large20.txt --proper-symmetry
python3 check_steiner_sixteen15.py --export-nine-edge-seeds 20 /tmp/wild-seeds20.txt
/tmp/wild-sixcycle16 /tmp/wild-nine20.txt 20 /tmp/wild-seeds20.txt
/tmp/wild-exteriors15 /tmp/wild-nine20.txt --proper-symmetry
/tmp/wild-sixcycle16 /tmp/wild-empty-mask20.txt 20 --wedges 0
test ! -s /tmp/wild-empty-mask20.txt
/tmp/wild-sixcycle16 /tmp/wild-one-center20.txt 20 --wedges 1
/tmp/wild-exteriors15 /tmp/wild-one-center20.txt --proper-symmetry
for mask in 3 5 9; do
    /tmp/wild-sixcycle16 "/tmp/wild-pair20-$mask.txt" 20 --wedges "$mask"
done
LC_ALL=C sort -u /tmp/wild-pair20-3.txt /tmp/wild-pair20-5.txt /tmp/wild-pair20-9.txt > /tmp/wild-pairs20.txt
/tmp/wild-exteriors15 /tmp/wild-pairs20.txt --proper-symmetry
for mask in 7 11 21; do
    /tmp/wild-sixcycle16 "/tmp/wild-three20-$mask.txt" 20 --wedges "$mask"
done
LC_ALL=C sort -u /tmp/wild-three20-7.txt /tmp/wild-three20-11.txt /tmp/wild-three20-21.txt > /tmp/wild-three20.txt
/tmp/wild-exteriors15 /tmp/wild-three20.txt --proper-symmetry
python3 check_steiner_three_isolates20.py /tmp/wild-three-isolates20.txt
/tmp/wild-exteriors15 /tmp/wild-three-isolates20.txt --proper-symmetry
python3 check_steiner_thirteen_active20.py --canonical /tmp/wild-thirteen-active20.txt
/tmp/wild-exteriors15 /tmp/wild-thirteen-active20.txt --proper-symmetry
python3 check_steiner_thirteen_active20.py --nine-supports /tmp/wild-nine-supports.txt
c++ -O3 -std=c++17 steiner_nine_support20.cpp -o /tmp/wild-nine-support20
/tmp/wild-nine-support20 /tmp/wild-nine-supports.txt /tmp/wild-nine-graphs.txt
/tmp/wild-exteriors15 /tmp/wild-nine-graphs.txt --proper-symmetry
python3 check_steiner_thirteen_active20.py --ten-supports /tmp/wild-ten-supports.txt
/tmp/wild-nine-support20 /tmp/wild-ten-supports.txt /tmp/wild-ten-graphs.txt --ten
/tmp/wild-exteriors15 /tmp/wild-ten-graphs.txt --proper-symmetry
for n in 11 12 13; do
    python3 check_steiner_thirteen_active20.py --support-size "$n" "/tmp/wild-supports-$n.txt"
    /tmp/wild-nine-support20 "/tmp/wild-supports-$n.txt" "/tmp/wild-graphs-$n.txt" --support-size "$n"
    /tmp/wild-exteriors15 "/tmp/wild-graphs-$n.txt" --proper-symmetry
done
c++ -O3 -std=c++17 steiner_fourteen_support11.cpp -o /tmp/wild-fourteen-support11
for cut in 30 32; do
    /tmp/wild-fourteen-support11 "$cut" "/tmp/wild-fourteen-cut-$cut.txt"
done
LC_ALL=C sort -u /tmp/wild-fourteen-cut-30.txt /tmp/wild-fourteen-cut-32.txt > /tmp/wild-fourteen-support11.txt
/tmp/wild-exteriors15 /tmp/wild-fourteen-support11.txt --proper-symmetry
for cut in 22 24; do
    /tmp/wild-fourteen-support11 "$cut" "/tmp/wild-fourteen-cut-$cut.txt"
done
LC_ALL=C sort -u /tmp/wild-fourteen-cut-22.txt /tmp/wild-fourteen-cut-24.txt > /tmp/wild-fourteen-support12.txt
/tmp/wild-exteriors15 /tmp/wild-fourteen-support12.txt --proper-symmetry
c++ -O3 -std=c++17 steiner_high_support13.cpp -o /tmp/wild-high-support13
for core in four three-01 three-12 three; do
    python3 check_steiner_high_support13.py "/tmp/wild-incidence-$core.txt" --core "$core"
    /tmp/wild-high-support13 "$core" "/tmp/wild-incidence-$core.txt" "/tmp/wild-high-graphs-$core.txt"
done
LC_ALL=C sort -u /tmp/wild-high-graphs-four.txt /tmp/wild-high-graphs-three*.txt > /tmp/wild-high-support13.txt
/tmp/wild-exteriors15 /tmp/wild-high-support13.txt --proper-symmetry
for t in 0 1 2 3 4 5; do
    /tmp/wild-fourteen-support11 --two-ten "$t" "/tmp/wild-two-ten-$t.txt"
    /tmp/wild-exteriors15 "/tmp/wild-two-ten-$t.txt" --proper-symmetry
done
```
