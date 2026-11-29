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
