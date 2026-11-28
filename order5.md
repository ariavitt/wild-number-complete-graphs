# Ten common edges with symmetry of order five

**Assertion with finite verification.** For any minimum proper coloring of K₁₅ or K₁₆ that admits a permutation of vertices of order 5 that permutes color classes, the wild number is 10. For K₁₅ without fixed vertices, one can choose a partition into triples that is preserved by the permutation itself. The first triple in this statement is chosen during construction. The initial lower bound was 10. Priority and external peer review are pending. [Conjecture 6.1 and Theorem 3.4](https://arxiv.org/html/2610.22142v1)

## Normalization

Each K₁₅ color skips one vertex, and these skips define a bijection between colors and vertices. By choosing trees inside five triples, we get ten edges. They are valid if and only if for each color all 15 cuts of five blocks are crossed: five individual triples and ten unions of two triples up to complement. For one color, closed triples consist of a missing vertex and one edge, closed six-sets consist of three edges.

We denote cycles of order 5 on moving vertices by Z/5 layers. The labels inside each layer grow according to the action of the permutation. The option with one five-cycle and ten fixed vertices is impossible: the color of a fixed vertex is invariant and must pair nine other fixed vertices with each other.

## Three five cycles

In each of the three layers, select a vertex with coordinate 0. The three colors that these vertices let through determine the remaining colors by shifts. Each of the three initial matchings must occupy seven different edge orbits. Three sets of orbits should break up all 21 orbits. Conversely, these conditions and covering each vertex except the missing one give the correct coloring.

There are 25 invariant partitions. When shifting x and y in Z/5, we take blocks from coordinates (i,i+x,i+y) in three layers. This is a complete list: an action on five blocks must be a five-cycle, since an invariant triple cannot consist of entire orbits of length 5. This means that the block takes exactly one vertex from each layer.

**Short existence check.** For an initial matching with a gap in the first layer, we write down the profile (a,b,c) of the number of its internal edges in each layer. Checking all 135,135 matchings on the remaining 14 vertices with a selection of seven different orbits gives three local estimates:

- with profile (1,0,0), matching eliminates no more than 9 out of 25 partitions;
- any other profile excludes no more than 7;
- profile (2,1,1) excludes no more than 5.

The partitions are invariant, so shifts of the same matching do not give additional prohibitions. For other initial colors in the profile, the first layer should be considered the missing vertex layer. If a special profile (1,0,0) occurs no more than once, no more than 9+7+7=23 are excluded in total. If it occurs twice, then the third profile is necessarily (2,1,1) in its own layer order: inside each five-cycle there are exactly two orbits of internal edges. In this case, the sum is no more than 9+9+5=23. Therefore, at least two partitions are always suitable. [Self-check of three local assessments](check_order5_free.py)

Direct enumeration of compatible triples of the original matchings strengthens the result: the exact minimum number of suitable invariant partitions is **6 out of 25** over 547,284,400 colorings in fixed coordinates.

## Two five-cycles and five fixed vertices

Each fixed color pairs the four fixed vertices other than its own and pairs the two five-cycles with each other. An intralayer edge would cease to be a matching under shifts. Therefore, on two layers, each fixed color sets one constant shift. All five shifts are different. We select the labels of the five fixed vertices by their color shift. On the fixed vertices themselves, there remain six coloring options K₅ with this naming: the program constructs them by choosing one of three pairings of four vertices for each color, checking for non-intersection of edges.

All edges between the two moving layers are now occupied. The remaining 70 edges form 14 orbits. Two initial matchings with gaps in the zero vertices of two layers must occupy seven additional orbits to each other. 8,294,400 normalized colorings were obtained, taking into account six options for K₅. The numbers in both searches refer to fixed coordinates, allowing isomorphisms between options.

There is no invariant partition into five triples here at all. With a five-cycle of blocks, a fixed vertex could not belong to any block. If each block is fixed, it cannot contain a moving vertex with an orbit of length 5. Therefore, a total collection of 1024 partitions was tested without such a restriction. The program reproduces the collection using an integer generator with a fixed initial state. For each normalized coloring, it requires **one common** partition that intersects all the necessary cuts for all fifteen colors. The search was successfully completed for each coloring. The choice of collection affects the ability to find witnesses, and the result for the found witness is established by an accurate check.

## Example beyond symmetries of order 7 and 15

Let's number three layers in a row from 0 to 14. An example is given by the following three initial colors and all their simultaneous intra-layer shifts:

    0:  (1,2) (3,5) (4,7)  (6,8)  (9,10) (11,14) (12,13)
    5:  (0,2) (1,6) (3,10) (4,14) (7,11) (8,13)  (9,12)
    10: (0,9) (1,12) (2,8) (3,11) (4,13) (5,6)   (7,14)

Let's complete each color to a perfect matching by adding one common vertex and an edge to the missing one. The number of other colors with which its combination gives one cycle of length 16 is 7 for the colors of the first layer, 10 for the second and 5 for the third. This is a coloring invariant. Each of the three values occurs exactly five times, so neither a seven-cycle nor a fifteen-cycle is possible on colors. Naming colors by missing vertices carries over this output to the K₁₅ vertices.

## Check and transfer to K₁₆

From the project directory run:

```sh
python3 check_order5_free.py
c++ -O3 -std=c++17 order5.cpp -o /tmp/wild-order5
/tmp/wild-order5
```

In K₁₆, a permutation of order 5 has at least one fixed vertex, since 16 is not divisible by 5. After its removal, K₁₅ remains with symmetry of the same order. The ten edges found remain connected after the vertex is returned, since each color connects it with one edge. For colorings without the assumption of symmetry, only the interval 10–11 is still known within the project. [Complete test program](order5.cpp)
