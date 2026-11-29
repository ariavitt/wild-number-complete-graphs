# Ten edges within distance twelve of a Steiner coloring

**Theorem.** In a minimum proper coloring of K₁₅, label each color by the vertex it misses. If at most twelve triples are closed by exactly one color, ten wild edges suffice. A counterexample on K₁₆ requires at least 52 four-sets closed by exactly one color.

The computational ingredient also applies independently of the hypothesis on closed triples. Given a Steiner triple system on 15 vertices, color edge xy by the third vertex of the line through x and y. Every minimum proper coloring that differs from this coloring on at most twelve edges, with colors labeled by their missing vertices, has a ten-edge witness.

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

## Consequence for K₁₆

On K₁₆, deleting any vertex from a counterexample gives a K₁₅ counterexample: a successful partition after deletion would still connect every color when the deleted vertex returns as a leaf in that color. At each deleted vertex at least thirteen triples must therefore be singly closed. Adding that vertex to a triple gives a four-set closed by the same colors in the completed matchings. Each such four-set is counted at its four vertices, giving at least 16 · 13 / 4 = 52.

## Coverage of the finite check

The catalog contains 80 systems. The Python checker verifies that every pair lies on a unique line. To distinguish systems it fixes two vertices a,b, removes the line through them, and records the cycle lengths of the union of their matchings on the remaining twelve vertices. For each a it sorts these records over b, then sorts the fifteen resulting records. This invariant takes 80 distinct values. Completeness uses the established classification into 80 isomorphism classes. Simultaneous relabeling of vertices and their missing colors preserves edge distance and connectivity. [Classification](https://doi.org/10.1002/jcd.21906) · [Catalog](steiner15-systems.txt) · [Invariant checker](check_steiner15_catalog.py)

For a fixed base system a changed color loses at least two of its seven edges, since its old and new matchings cover the same fourteen vertices. The number of changed edges equals the sum, over colors, of the numbers of new edges in their matchings. Changing just one color is impossible because the retained classes determine the remaining edges. Thus any nonidentity recoloring within distance twelve changes between two and six colors.

For each such set of k colors the checker holds the other colors fixed. Within the union of the k original classes it enumerates matchings for each named color, leaving its named vertex unmatched. It pairs the least remaining vertex with each available neighbor. Every changed color contributes at least two new edges, so a single color may contribute at most 12 − 2(k − 1). The checker combines edge-disjoint matchings within the total budget. Every complete tuple covers the original union since it has exactly 7k distinct edges. Each actual recoloring is visited once for its base system.

For each base system the checker generates 64 partitions into five triples that connect all its original colors. For every candidate matching it then tests connectivity directly after contracting each triple to one vertex. Each matching receives a 64-bit mask of successful partitions. At each complete tuple the masks of all its changed matchings must have a common bit. The corresponding partition also works for the retained classes and supplies two tree edges per triple. The choice of the 64 partitions affects which witnesses are found. Coverage of recolorings is exhaustive, and failure to find a common bit aborts the check.

The run covered 794,640 choices of a base and a set of colors and 11,376,404 nonidentity recolorings counted across bases. Independently for each base, the number at distance four is checked against the number of alternating squares on ordinary vertices: the only possible change at distance four exchanges the two colors of one such square. [Enumeration and connectivity checker](steiner_distance15.cpp)

Run from the repository root with Python 3 and a C++17 compiler.

```sh
python3 check_steiner15_catalog.py
python3 check_steiner_hexagon15.py
c++ -O3 -std=c++17 steiner_distance15.cpp -o /tmp/wild-steiner-distance15
/tmp/wild-steiner-distance15 steiner15-systems.txt
```
