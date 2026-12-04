// Fourteen active vertices with a prescribed support for the twelve exterior triangles.
#include "steiner_canonical_row.h"
#include <fstream>
#include <functional>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>

struct Search {
    int size;
    int matched_across;  // Support points whose matching partners are outside.
    int cut;
    int twice;  // Number of support points on exactly two exterior triangles, for size 13.
    Row degree{};
    std::set<Row> graphs;

    int outside_degree(int v) const { return 14 - size - (v < matched_across); }

    // A cut made by moving support vertices to the outside shore gains
    // sum(d-r) minus twice the number of edges among the moved vertices.
    bool oversized_cut(const Row& inside, int moved, int choices, int current) const {
        if (current > 32) return true;
        for (; choices; choices &= choices-1) {
            int v = vertex(choices);
            int gain = degree[v] - outside_degree(v) - 2*pop(inside[v] & moved);
            if (gain > 0 && oversized_cut(inside, moved | (1<<v),
                                          choices & (choices-1), current + gain)) return true;
        }
        return false;
    }

    void finish(const Row& inside) {
        if (size == 12 && oversized_cut(inside, 0, (1<<size)-1, cut)) return;
        Row graph = inside;
        for (int t = 0; t < 14-size; ++t) {
            int u = size + t;
            for (int v = 0; v < size; ++v) {
                if (v < matched_across && v == t) continue;
                graph[u] |= 1 << v;
                graph[v] |= 1 << u;
            }
            for (int s = 0; s < t; ++s) {
                if (s >= matched_across) continue;
                graph[u] |= 1 << (size + s);
                graph[size+s] |= 1 << u;
            }
        }
        for (int u = 0; u < 14; ++u)
            for (int v = 0; v < u; ++v)
                if ((graph[u] & (1 << v)) && pop(graph[u] & graph[v]) < 2) return;
        if (size == 13) {
            // A degree-four point off the leave has two different perfect
            // matchings on its neighborhood, one from singles and one from doubles.
            for (int i = 0; i < 14; ++i) {
                int neighbors = graph[i];
                if (pop(neighbors) != 4) continue;
                int a = vertex(neighbors);
                bool cycle = false;
                for (int b = neighbors ^ (1<<a); b; b &= b-1)
                    if (pop(graph[a] & graph[vertex(b)] & neighbors) == 2) cycle = true;
                if (!cycle) return;
            }
            if (oversized_cut(inside, 0, (1<<size)-1, cut)) return;
        }
        graphs.insert(canonical_row(graph));
    }

    // Later vertices still induce an empty partial graph. Their remaining
    // demands must be realizable as the degrees of a simple graph.
    bool graphical_tail(const Row& partial, int start) const {
        Row needs{};
        int count = size-start;
        for (int i = 0; i < count; ++i) {
            needs[i] = degree[start+i] - pop(partial[start+i]);
            if (needs[i] >= count) return false;
        }
        while (count > 0) {
            std::sort(needs.begin(), needs.begin()+count, std::greater<int>());
            int highest = needs[0];
            if (!highest) return true;
            if (highest >= count || needs[highest] == 0) return false;
            for (int i = 1; i <= highest; ++i) --needs[i];
            for (int i = 1; i < count; ++i) needs[i-1] = needs[i];
            --count;
        }
        return true;
    }

    // With four remaining vertices there are at most six undecided edges.
    // Complete them directly; finish() identifies isomorphic outputs.
    void finish_tail(Row& graph, int u) {
        if (u == size) {
            finish(graph);
            return;
        }
        int free = 0;
        for (int v = u+1; v < size; ++v)
            if (pop(graph[v]) < degree[v]) free |= 1<<v;
        int need = degree[u]-pop(graph[u]);
        for (int m = free;; m = (m-1)&free) {
            if (pop(m) == need) {
                graph[u] |= m;
                for (int b = m; b; b &= b-1) graph[vertex(b)] |= 1<<u;
                finish_tail(graph, u+1);
                for (int b = m; b; b &= b-1) graph[vertex(b)] ^= 1<<u;
                graph[u] ^= m;
            }
            if (!m) break;
        }
    }

    // Keep one partial graph under permutations preserving target degrees,
    // outside degrees, and the prefix of vertices whose rows are complete.
    void generate(const Row& initial = {}, int start = 0) {
        std::set<Row> layer{initial};
        for (int u = start; u < size && !layer.empty(); ++u) {
            if (size == 13 && size-u <= 4) {
                for (Row graph : layer) finish_tail(graph, u);
                return;
            }
            Row cells{};
            int count = 0;
            for (int v = 0; v < size; ++v) {
                if (v == 0 || v == u+1 || v == matched_across || degree[v] != degree[v-1]) ++count;
                cells[count-1] |= 1 << v;
            }
            std::set<Row> next;
            for (const Row& partial : layer) {
                int need = degree[u] - pop(partial[u]);
                int free = 0;
                for (int v = u+1; v < size; ++v)
                    if (pop(partial[v]) < degree[v]) free |= 1 << v;
                if (need > pop(free)) continue;
                for (int m = free;; m = (m-1) & free) {
                    if (pop(m) == need) {
                        Row g = partial;
                        g[u] |= m;
                        for (int bits = m; bits; bits &= bits-1) g[vertex(bits)] |= 1 << u;
                        if (size < 12 || graphical_tail(g, u+1))
                            next.insert(canonical_row(g, cells, count));
                    }
                    if (!m) break;
                }
            }
            // After a whole degree group is complete, its vertices cannot be
            // exchanged with any remaining group. Process each prefix separately.
            if (size == 13 && u+1 < size &&
                (u+1 == matched_across || degree[u+1] != degree[u])) {
                for (const Row& prefix : next) generate(prefix, u+1);
                return;
            }
            layer.swap(next);
        }
        for (const Row& g : layer) finish(g);
    }

    void thirteen_point_profile() {
        Row targets{};
        int n = 0;
        auto append = [&](int d, int count) {
            while (count-- > 0) targets[n++] = d;
        };
        append(10, 2);
        append(8, twice);
        append(6, 10-2*twice);
        append(4, twice+1);
        // The unique nonneighbor of the outside point can have any degree
        // in the profile. The other support points all see the outside point.
        for (int p = 0; p < size; ++p) {
            if (p && targets[p] == targets[p-1]) continue;
            degree[0] = targets[p];
            int next = 1;
            for (int i = 0; i < size; ++i)
                if (i != p) degree[next++] = targets[i]-1;
            generate();
        }
    }

    void degrees(int v, int left) {
        if (v == size) {
            if (!left) generate();
            return;
        }
        int outside = outside_degree(v);
        // Moving v across the cut increases its size by degree[v] - outside.
        int max_residual_degree = size == 12 ? 10 : 12;
        int limit = std::min({left, outside+32-cut, max_residual_degree-outside});
        for (int d = 4-outside; d <= limit; d += 2) {
            if (v && v != matched_across && d < degree[v-1]) continue;
            degree[v] = d;
            degrees(v+1, left-d);
        }
    }
};

int main(int argc, char** argv) {
    Search search{};
    if (argc == 4 && std::string(argv[1]) == "--two-ten") {
        const std::string profile = argv[2];
        if (profile.size() != 1 || profile[0] < '0' || profile[0] > '5')
            throw std::runtime_error("expected a profile from 0 through 5");
        search.size = 13;
        search.cut = 12;
        search.matched_across = 1;
        search.twice = std::stoi(profile);
        search.thirteen_point_profile();
    } else if (argc == 3) {
        const std::string value = argv[1];
        if (value != "22" && value != "24" && value != "30" && value != "32")
            throw std::runtime_error("invalid cut size");
        search.cut = std::stoi(value);
        search.size = search.cut <= 24 ? 12 : 11;
        int outside = 14-search.size;
        int outside_edges = (12*outside-search.cut)/2;
        search.matched_across = search.size*outside-search.cut;
        search.degrees(0, 2*(48-search.cut-outside_edges));
    } else {
        throw std::runtime_error("expected cut and output file or --two-ten profile output");
    }
    std::ofstream out(argv[argc-1]);
    for (const Row& g : search.graphs) {
        for (int i=0; i<14; ++i) out << (i ? " " : "") << g[i];
        out << '\n';
    }
    out.close();
    if (!out) throw std::runtime_error("failed to write graphs");
    std::cout << "Cut " << search.cut << ": " << search.graphs.size() << " residual classes\n";
}
