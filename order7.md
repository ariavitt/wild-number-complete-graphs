# Any admissible first triple with symmetry of order seven

**Claim with finite verification.** Let the minimum proper coloring of K₁₅ admit a permutation of vertices of order 7, preserving the partition of edges into colors (with possible permutation of colors). Any triple whose cut is crossed by an edge of each color extends to a suitable partition into five triples. The trees on these triples have ten common edges. Therefore, wild number is equal to ten by the lower bound of Theorem 3.4. We have not established priority for this special case. [Hypothesis and lower bound](https://arxiv.org/html/2610.22142v1)

## Completeness of enumeration

Each color is associated with the only vertex it missed. This bijection translates the action on colors into action on vertices. A permutation of order seven on 15 vertices has either one seven-cycle and eight fixed points, or two seven-cycles and one fixed point. In the first case, we take the color of any fixed vertex. Its matching is invariant and must pair the remaining seven fixed vertices with each other: the partner of the fixed vertex is also fixed. This is impossible.

In the second case, we denote the fixed vertex by the number 14, the cycles by two layers Z/7 with labels 0,...,6 and 7,...,13. The permutation adds one in both layers. The matching of color 14 connects the layers: the orbit of the inner edge would cover the seven vertices of the layer with a multiplicity of two. The shift of the origin of the second layer allows us to write this class as seven pairs (i,i+7).

After removing these edges, 98 edges remain in 14 orbits of length seven. The colors of the missing vertices 0 and 7 define the entire coloring with their seven shifts. Each of the two initial matchings requires seven edges from pairwise different orbits, otherwise its shifts overlap. The sets of orbits of both matchings must be mutually complementary. These conditions and proper coverage of 14 vertices by each matching are also sufficient. The first program lists the matchings, then matches the sets of orbits. The second one first selects seven orbits and then builds matchings by choosing one edge in each. This results in 797,448 normalized colorings. This count uses fixed coordinates and may include isomorphic colorings.

## Checking a specified first triple

Simultaneous replacement of the x coordinate by kx+t in both layers (k=1,...,6) and the exchange of layers preserve the normalized family. Even if a particular coloring goes into another, that one is present in the same complete search. Therefore, it is enough to process nine types of first triples. For a fixed type, only colorings are excluded where some color completely avoids its cut.

| First triple | Colorings where it is admissible | Archived partitions |
|---|---:|---:|
| 0,1,2 | 599684 | 90 |
| 0,1,3 | 613179 | 88 |
| 0,1,7 | 678948 | 81 |
| 0,1,9 | 612866 | 90 |
| 0,1,10 | 608866 | 97 |
| 0,1,11 | 612990 | 94 |
| 0,1,14 | 679016 | 90 |
| 0,7,14 | 0 | 0 |
| 0,8,14 | 679632 | 99 |

For each case taken into account, **one** archival partition with the specified first triple, suitable for all fifteen colors, is required. The five blocks have 15 cuts up to complement: five individual blocks and ten unions of two blocks. The checking program for each edge marks the cuts that this edge intersects. It combines the marks inside each matching and checks all its shifts. At the end, for each pair of initial matchings, the sets of admissible witnesses of both families of shifts and a fixed color intersect. In the type {0,7,14}, the edge (0,7) and the missing vertex 14 explain the zero row.

The command from the project directory is `python3 check_order7.py --anchors`. It runs on standard Python, regardless of random archive searches. To reproduce the search itself, use `python3 order7.py --anchors --generate`. A separate short archive of 124 partitions is checked with the `python3 check_order7.py` command for a task without a given first block. [Witnesses for a given triple](order7-anchors.json) · [Enumeration and Search](order7.py) · [Check by cuts](check_order7.py)

## Connection with the previous class and with K₁₆

An example outside the cyclic class is given by two matchings in the specified coordinates:

    0 missing: (1,2), (3,5), (4,7), (6,8), (9,10), (11,13), (12,14)
    7 missing: (0.3), (1.9), (2.13), (4.10), (5.14), (6.11), (8.12)

Let's complete each color to a perfect matching K₁₆. For each color, we count the other colors with which its union is one cycle of length 16. The results for colors 0,...,6 are 8, for colors 7,...,13 are 6, and for color 14 the result is 14. If there was a symmetry acting on 15 vertices as a single cycle, this invariant would be the same for all colors.

Any permutation of order seven on 16 vertices has a fixed vertex. Removing such a vertex from the minimum proper coloring of K₁₆ yields the considered minimum proper coloring of K₁₅, and the permutation is still of order seven. Ten edges on K₁₅ are also suitable after returning the deleted vertex: in each color this vertex is connected by one edge to the connected graph. This sets the exact value for all minimum proper colorings of K₁₆ with this symmetry. For arbitrary coloring, the bounds remain 10–11.
