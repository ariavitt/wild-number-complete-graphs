# Five profiles with a single isolated triple on K₁₅

If a minimum proper coloring of K₁₅ has no ten-edge witness, at least **27,810** partitions into five triples have exactly one closed cut in exactly one color. The cut isolates a single triple. Consequently, the counterexample search needs to cover only the five profiles **8, 9, 10, 11, 12** in our numbering. This reduction uses NOELOO6’s guarantee of 27,810 layouts that clear all two-triple cuts and leave at most one disconnected color. This is a separate sufficient set of cases from the [seven-profile reduction](joint-moment15.md). Each reduction guarantees a choice of starting layout within any counterexample. [External proof and certificate](https://github.com/NOELOO6/wild-number/tree/fa2ec9b3bf7a3ed44a3b7354635ec0641883b89d/cases/k15/pair-cuts)

Among the 14 profiles of a disconnected marked color, profiles 0–5 close one two-triple cut, and profiles 6, 7 and 13 close a single-triple cut and two two-triple cuts. Profiles 8–12 have exactly one closed cut and it is a single triple. This can be checked on the representatives printed by `python3 near_profiles15.py` with color zero given by the pairs (1,2), (3,4), …, (13,14). [Profile classification](near_profiles15.py)

NOELOO6’s fixed-triple certificate bounds the number of these failing partitions for any particular isolated triple by 8,445. Thus a K₁₅ counterexample must have at least four distinct triples each closed by exactly one color. For a K₁₆ counterexample this applies after deleting every vertex v. Adding v back gives at least four four-sets containing each vertex that are closed under exactly one perfect matching. Counting incidences between vertices and these four-sets gives at least **16 distinct four-sets**. The C++ replay of the external certificates checked the 27,810 bound over 7,408,571 third matchings and the 8,445 bound over 10,010 ordered pair charts. [Fixed-triple bound and replay commands](https://github.com/NOELOO6/wild-number/tree/fa2ec9b3bf7a3ed44a3b7354635ec0641883b89d/cases/k15/pair-cuts#a-single-remaining-rooted-triple)

## Exchanges and SAT constraints

For all five rooted profiles, the archive now gives a proper coloring and a starting layout from which every one of the 90 single exchanges fails, along with a successful pair of successive exchanges. The two added examples cover profiles 11 and 12. The verifier checks the closed-cut type of each rooted example and tests connectivity on the graph itself for every single exchange and for the supplied repair. [Earlier examples](one-swap-obstructions.json) · [New examples](one-swap-rooted-additions.json) · [Verifier](check_stuck15.py)

The counterexample encoder supports `--swap-radius 2`. It enumerates the 90 partitions at distance one and the 3,375 new partitions at distance two, counting each unordered partition once. If color zero still fails, the partition already has a closed cut. Otherwise, the encoder requires at least one of its cuts to be closed. It removes cuts already known to be open in the starting layout and deduplicates identical clauses. Every full counterexample satisfies these extra requirements. [Encoder](search_counterexample15.py)

| Profile | Distinct swap clauses | SAT status at 30,000 conflicts per call |
| ---: | ---: | --- |
| 8 | 2,168 | UNKNOWN |
| 9 | 1,944 | UNKNOWN |
| 10 | 2,090 | UNKNOWN |
| 11 | 2,244 | UNKNOWN |
| 12 | 1,806 | UNKNOWN |

Each run used MiniSat through Python-SAT. The unrestricted K₁₅ and K₁₆ cases remain open in this project.

```sh
python3 check_stuck15.py
python3 search_counterexample15.py --profile 8 --swap-radius 2 --conflicts 30000 --cnf /tmp/k15-profile-8.cnf
```

## Multiplicities of closed triples

**A counterexample on K₁₅ requires at least seven triples closed by exactly one color. A counterexample on K₁₆ requires at least 28 four-sets closed by exactly one color.** These strengthen the respective fixed-triple bounds of four and 16 above. A subsequent Steiner completion argument raises the bounds to seventeen and 68. [Proof and finite check](steiner-distance15.md)

Label the colors of K₁₅ by their missing vertices. Let m(T) count the colors closing a triple T, and let h, d, t count triples of multiplicity one, two, three respectively. Each edge xy of color c contributes one occurrence of the triple {x,y,c}. This counts all closures since a matching that closes an odd triple must miss one of its vertices and pair the other two. In particular h + 2d + 3t = 105.

For each fixed pair x,y the sum of multiplicities of triples containing the pair is exactly three. One occurrence comes from edge xy. One comes from the edge of color x incident to y, and one from the edge of color y incident to x. These are distinct occurrences even if their triples coincide. Consequently each pair in a double triple belongs to exactly one single triple, and to no other double triple. Counting its three pairs for every double triple gives 3d ≤ 3h.

Complete the coloring at a new root. Let R count unordered color pairs whose alternating cycle through the root has length four. Each such pair closes the same triple off the root. Conversely, two colors closing the same triple form an alternating four-cycle with the root. Thus R = d + 3t = 105 − h − d. NOELOO6's root-cycle theorem gives a witness whenever R ≥ 92. A counterexample therefore has 14 ≤ h + d ≤ 2h, proving h ≥ 7. Equality forces (h,d,t) = (7,7,28). For K₁₆ apply the bound at each of its 16 possible roots. Each singly closed four-set is counted at four roots, giving at least 16 · 7 / 4 = 28. [Root-cycle theorem and certificate](https://github.com/NOELOO6/wild-number/tree/fa2ec9b3bf7a3ed44a3b7354635ec0641883b89d/cases/k15/pair-cuts)

### Search restrictions when h is small

For a fixed color its seven closed triples are its seven matching edges together with its missing vertex. Permuting the edges acts transitively on the seven choices. Each profile below has a unique isolated triple. Dividing the profile total for a fixed color by seven therefore gives the exact number with a prescribed isolated triple, before testing other colors.

| Profile | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Partitions per prescribed triple and closing color | 2,880 | 2,880 | 5,760 | 1,920 | 960 |

Each of the 27,810 required one-failure partitions has a singly closed triple: any second color closing that triple would also fail. Thus a set of profiles with combined table entry B accounts for at most hB of these partitions. For h ≤ 9, profiles 11 and 12 together account for at most 25,920, forcing at least 1,890 partitions among profiles 8, 9, 10. At h = 7, excluding 8 and 12 instead leaves at least 930 among 9, 10, 11. Interchanging 8 and 9 yields the same bound among 8, 10, 11. These guarantees apply to separate searches and do not require a common witness across the three lists. [Reproduce the profile totals](near_profiles15.py)
