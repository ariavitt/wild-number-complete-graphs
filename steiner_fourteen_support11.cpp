// Fourteen active vertices, with twelve exterior triangles on eleven or twelve of them.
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

    // Keep one partial graph under permutations preserving target degrees,
    // outside degrees, and the prefix of vertices whose rows are complete.
    void generate() {
        std::set<Row> layer{Row{}};
        for (int u = 0; u < size && !layer.empty(); ++u) {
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
                        if (size != 12 || graphical_tail(g, u+1))
                            next.insert(canonical_row(g, cells, count));
                    }
                    if (!m) break;
                }
            }
            layer.swap(next);
        }
        for (const Row& g : layer) finish(g);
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
    if (argc != 3) throw std::runtime_error("expected cut size and output file");
    const std::string value = argv[1];
    if (value != "22" && value != "24" && value != "30" && value != "32")
        throw std::runtime_error("invalid cut size");
    int cut = std::stoi(value);
    int size = cut <= 24 ? 12 : 11;
    int outside = 14-size;
    int outside_edges = (12*outside-cut)/2;
    int matched_across = size*outside-cut;
    Search search{size, matched_across, cut, {}, {}};
    search.degrees(0, 2*(48-cut-outside_edges));
    std::ofstream out(argv[2]);
    for (const Row& g : search.graphs) {
        for (int i=0; i<14; ++i) out << (i ? " " : "") << g[i];
        out << '\n';
    }
    out.close();
    if (!out) throw std::runtime_error("failed to write graphs");
    std::cout << "Cut " << cut << ": " << search.graphs.size() << " residual classes\n";
}
