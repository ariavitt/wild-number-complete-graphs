# Wild number for complete graphs K₁₃–K₁₆

| Graphs | Status |
| --- | --- |
| K₁₃, K₁₄ | For each minimum proper coloring, the minimum size of the common edge set is 9. |
| K₁₅ | For each such coloring the minimum lies between 10 and 11. For several classes of colorings the manuscripts establish the exact value 10. |
| K₁₆ | NOELOO6 reports a computer-assisted proof of the exact value 10 for every minimum proper coloring. |

The manuscripts in this repository have no external peer review. The unrestricted K₁₅ case remains open in the sources checked on December 5, 2026. The external K₁₆ argument combines Lean reductions with exhaustive C++ searches and a written justification. Its singleton vertex can be chosen freely, while K₁₅ requires a prescribed singleton. [External K₁₆ proof and replay](https://github.com/NOELOO6/wild-number/blob/94729409d8ef452d4998e4e6e83ae3c95839bf37/cases/k16/rainbow-six/exact.md) · [K₁₅ status](https://github.com/NOELOO6/wild-number/blob/94729409d8ef452d4998e4e6e83ae3c95839bf37/cases/k15/README.md)

To reproduce the calculations, run `./check_all.sh` on macOS or Linux with Python 3.9+, C and C++17 compilers. The script checks numerical bounds, witness archives, exhaustive enumerations and the SAT certificate of branch 364. The general counting argument for K₁₃ and K₁₄ is given in the [manuscript](proof-k13-k14.md).

## Statement of the problem

For any proper coloring of the edges of a complete graph on 13 vertices in 13 colors, we look for nine edges W. Adding the same W to the edges of any single color should produce a connected graph on all vertices. The general lower bound from §3.3.1 gives nine. For all minimum proper colorings of K₁₃ and K₁₄, a manuscript with a proof of the upper bound has been prepared. There is no external review available yet. [Conjecture 6.1 and definitions](https://arxiv.org/html/2610.22142v1)

## Argument for all minimum proper colorings of K₁₃ and K₁₄

Counting disjoint pairs of bad triples and estimating the sum of the squares of their degrees eliminates blocking of all 280 partitions. This covers both cases of the A13 reduction. The main argument can be read in its entirety, and the final numerical estimates can be checked with the `python3 check_bounds.py` command from this directory. [Manuscript](proof-k13-k14.md) · [Checking the bounds](check_bounds.py)

For a given coloring, the `python3 construct_wild.py colors.json` command returns nine edges and checks connectivity for all 13 colors. Input is a JSON array of 13 lists of edges, one list per color; each edge is specified by a pair of integer vertex numbers from 0 to 12 for K₁₃ and from 0 to 13 for K₁₄. [Constructive algorithm](construct_wild.py)

## Result for cyclic colorings

**For every minimum proper coloring of K₁₃ in which a cyclic shift of vertices preserves the partition into color classes, the minimum size of W is nine.** By a cyclic shift we mean a permutation consisting of a single 13-cycle. Below is a finite proof with explicit witnesses. We have not established priority for this special case.

1. Let's number the vertices with remainders modulo 13 so that the shift adds one. Each color has exactly six edges. Indeed, a color is a matching of size no more than six, and 13 colors cover 78 edges. Each color misses one vertex, and each vertex misses one color. Let's denote the color by the missing vertex.
2. Six pairs of color 0 form a perfect matching on vertices from 1 to 12. All other classes are obtained by its shifts. The shifts of one pair cover all 13 edges of its cyclic length. Therefore, the necessary and sufficient condition for the original six pairs is six different lengths from 1 to 6.
3. Searching through all 10,395 matchings gives 133 suitable ones. The program selects the smallest free vertex, iterates through all variants of its partner and recursively pairs the remaining ones. Multiplying the labels by a nonzero residue modulo 13 transfers both the coloring and W. Thus, 133 options are divided into 14 orbits.
4. For each of the 14 representatives, the archive records a set W of size nine. The checking program builds all 13 color classes, adds W and traverses the whole graph starting at vertex 0. All vertices were reached in all 182 checks. Together with the lower bound, this proves equality for the stated class. [Witnesses](cyclic-witnesses.json) · [Search and check](cyclic.py)

From the project directory, run `python3 cyclic.py`. All you need is the Python standard library. To regenerate the witnesses, use `python3 cyclic.py --generate`.

## Branch No. 364 for the general case

@aadrianvv's reduction splits the auxiliary problem A13(0) into 773 types based on the colors of the eight edges from vertex 6 on the nine remaining vertices. The original log shows branches 364 through 772 as unrun. For branch 364, in neighbor order 0, 1, 2, 3, 4, 5, 7, 8, the colors are 1, 7, 9, 10, 5, 11, 0, 4. [Definition of A13 and conditional Theorem 13](https://github.com/1337isnot1337/solved-conjectures/blob/9fdb4ff76156550fbb0562aa3e9967310d95d6ab/results/wild-number-complete-graphs/continuation/attempt3/REPORT.md) · [Source log](https://github.com/1337isnot1337/solved-conjectures/blob/9fdb4ff76156550fbb0562aa3e9967310d95d6ab/results/wild-number-complete-graphs/continuation/attempt4/cubes/README_RESUME.txt)

For this branch, Kissat 4.0.4 returned UNSAT in two encodings. The archive includes a simpler one, where there are no additional restrictions on the number of bad triples and lexicographic elimination of symmetries. It has 3,096 variables and 11,160 clauses. It requires that each partition into three triples contains a labeled bad triple, and justifies each label with one of the generator conditions. One-way implications suffice. A counterexample could mark all genuinely bad triples. The contradiction certificate is checked by drat-trim, then shortened and re-checked. The archive proves the unsatisfiability of a specific formula. The transfer to graphs uses the definitions and reduction of the authors. For all K₁₃ along this path, both auxiliary problems A13(0) and A13(1) will be needed.

For offline testing, run `python3 verify.py` on a system with the C compiler `cc` (macOS or Linux). The program checks the formula’s SHA-256 digest, decodes eight fixed colors, compiles the verifier in a temporary folder, and verifies the attached certificate. On the test machine, checking the trimmed certificate took about 19 seconds. [Formula](cube-364/formula.cnf) · [Certificate](cube-364/proof.drat.gz) · [Check](verify.py)

The formula was obtained by the `python3 mkcube.py 0 N 364 cube.cnf` team from the attempt4 directory with Python 3.9.6 and python-sat 1.9.dev25. The solver is launched as `kissat -q --unsat cube.cnf cube.drat`. The SHA-256 of the formula is equal to `61098e6ec80e6d28fe6d05f1a66fe4d6c845e03635e31c657bd4bbdc1442d29d`. The drat-trim checker is included with the original license. [Generator](https://github.com/1337isnot1337/solved-conjectures/blob/9fdb4ff76156550fbb0562aa3e9967310d95d6ab/results/wild-number-complete-graphs/continuation/attempt4/mkcube.py) · [Kissat](https://github.com/arminbiere/kissat/tree/8af8e56f174b778aef3aa45af9f739b2a5f492c2) · [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985)


Additionally, for branch #365, the base formula obtained by the command `python3 mkcube.py 0 N 365 c365.cnf` has SHA-256 `0efdb77e49bdb022a321ba67440f271a6b485de2cb8087e61f915401b7cde867`. With the same versions of Kissat and drat-trim, UNSAT and `s VERIFIED` were obtained. The verified binary DRAT hash is `807166940f09a0a1f5ce64bc25e65312c917c80b208725adfd9fb4f20cb6466a`. Reproduction parameters and hashes are recorded for this branch. The proof in the manuscript covers it through the general counting argument independently of SAT.

## Continuation for K₁₅ and K₁₆

For any minimum proper coloring, 11 edges are sufficient. For cyclic colorings of K₁₅ and their extensions on K₁₆, ten is sufficient. For an arbitrary minimum proper coloring of K₁₅, it remains to establish whether ten suffice. From the project directory, run `python3 bound15.py` to check the probabilistic estimate and `python3 k15.py` to check all cyclic witnesses. [Manuscript](proof-k15-k16.md) · [Archive of witnesses](k15-witnesses.json)

For a given coloring, the `python3 construct15.py colors.json` command finds 11 edges and checks the connectivity of each of the 15 colors. The file must contain a JSON array of 15 lists of edges (pairs of integers with vertices numbered starting from zero). [Constructive search](construct15.py)

## Additional checks of the manuscript for K₁₃

Let us denote by G the number of partitions of nine points without bad triples, by N₂ the number of partitions with exactly two bad triples, and by F the left side of (2) of the manuscript. We use the actual degrees dᵢ and codegrees cᵢⱼ of the family of distinct bad triples. The terms discarded in the estimate give the exact identity

    2352G = 28F + 784N₂ + Σᵢ<ⱼ [28cᵢⱼ − 8(dᵢ+dⱼ) + 3b]².

Indeed, for every triple outside B, the number of ways to complete it with two good triples is equal to ten minus the number of bad triples disjoint from it plus the number of pairs where both triples are bad. After summation, we get 3G = 840−30b+2P+N₂. The sum of squares in the identity is the remainder after subtracting from cᵢⱼ its projection onto the linear functions of the two vertices, as in §2 of the manuscript. In particular, for each suitable quadruple with k=0 there are at least ten successful partitions: for b ≥ 28 we have 84G ≥ 780, for b ≤ 27 we use 280−10b ≥ 10.

The `python3 audit_k13.py` command compares the exact identity with the direct count of all 280 partitions. On all valid quadruples of 14 cyclic representatives, it also checks the list of triples with the actual cuts of each matching and checks the formula for the numbers of occurrences for each vertex. A total of 4,797 four-sets were verified. The actual minima for the number of successful splits in the three tested groups were 51, 48 and 50. This is an additional test using examples. The general conclusions are based on proofs in the manuscripts. [Verification code](audit_k13.py)

## Extending two triples and replacing three colors

Any admissible pair of triples in K₁₅ extends to at least 18 suitable partitions of sizes 3,3,3,6. There is an explicit coloring and an admissible pair for which the goal of five triples is unattainable; changing a pair in the same coloring gives a ten-edge witness. For any cyclic coloring, after one arbitrary change of three color classes on the same set of edges, the exact value 10 is obtained. [Proof, example and verification commands](anchors-and-recoloring.md)

With the first triple fixed, a sufficient condition is obtained through cuts of the remaining 12 vertices. In all cyclic colorings, any admissible first triple is suitable. From the project directory, run `python3 first_triple.py`. [Proof of condition and results](anchors-and-recoloring.md#fixing-only-the-first-triple)

For all minimum proper colorings K₁₅ with symmetry of order 7, the extendibility of any admissible first triple is proved. For K₁₅ and K₁₆ with such symmetry, ten edges are sufficient. [Proof and independent verification of the archive](order7.md)

With symmetry of order 5, ten edges are sufficient for K₁₅ and K₁₆. For an action on K₁₅ without fixed points, at least six of the 25 invariant partitions are always suitable. [Proof and two reproducible tests](order5.md)

For colorings partitioned 7+8 (and 8+8 on K₁₆), in which each color is entirely internal or entirely crossing, the exact value 10 has been proven. For each admissible first block of composition 1+2 there are at least 48 extensions of the type indicated in the proof. [Manuscript, asymmetric example and constructor](split15.md)

The condition of splitting into two parts is weakened: two mixed colors are allowed. For any such minimum proper coloring of K₁₅ or K₁₆, the exact value 10 is obtained. The constructor can find the cut independently. [Proof and reproducible example](mixed15.md)

Without symmetry conditions, ten edges are sufficient simultaneously for at least 14 of the 15 colors K₁₅ and K₁₆. For K₁₅ there are at least **89,440** suitable partitions into five triples. In any counterexample to the full 15-color claim, there would be at least **12,035** partitions of the seven specified types with a single failure. For each type, an example is constructed in which one exchange of vertices is not enough to correct a fixed partition. [Reduction to seven types and testable examples](joint-moment15.md)

For one explicit coloring, it is also verified that even exact probabilities of joint failure across all color triples are compatible with the abstract model without complete success. [Counting for three colors and nine cases](third-moment15.md) · [Counterexample search formulation](near15.md)

NOELOO6’s bound for layouts clearing all two-triple cuts gives a separate reduction of the K₁₅ counterexample search to five profiles with a single isolated triple. All five now have checked examples requiring two exchanges from a designated starting layout. [Five-profile reduction, examples and SAT constraints](rooted-search15.md)

A ten-edge witness exists for every minimum proper coloring of K₁₅ with at most nineteen singly closed triples. With exactly twenty, a counterexample would require a six-cycle leave with at least four singly closed triples of consecutive cycle vertices. Its residual graph must use fourteen or fifteen vertices. With exactly fourteen, the twelve exterior triples entirely on those vertices must together use at least thirteen of them. If they use exactly thirteen, at most one of those points can belong to just one of the twelve triples. The manuscript also gives the earlier necessary bound of 80 singly closed four-sets for a hypothetical K₁₆ counterexample. Within 27 changed edges of any Steiner coloring, at least 203 five-triple partitions work. [Proof, catalog and replay commands](steiner-distance15.md)
