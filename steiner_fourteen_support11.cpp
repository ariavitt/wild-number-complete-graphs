// Fourteen active vertices, with twelve exterior triangles on eleven of them.
#include "steiner_canonical_row.h"
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>

struct Search {
    int matched_across;  // Support points whose matching partners are outside.
    int cut;
    Row degree{};
    std::set<Row> graphs;

    int outside_degree(int v) const { return v < matched_across ? 2 : 3; }

    void finish(const Row& inside) {
        Row graph = inside;
        for (int t = 0; t < 3; ++t) {
            int u = 11 + t;
            for (int v = 0; v < 11; ++v) {
                if (v < matched_across && v == t) continue;
                graph[u] |= 1 << v;
                graph[v] |= 1 << u;
            }
            for (int s = 0; s < t; ++s) {
                if (matched_across == 1 && s == 1 && t == 2) continue;
                graph[u] |= 1 << (11 + s);
                graph[11+s] |= 1 << u;
            }
        }
        for (int u = 0; u < 14; ++u)
            for (int v = 0; v < u; ++v)
                if ((graph[u] & (1 << v)) && pop(graph[u] & graph[v]) < 2) return;
        graphs.insert(canonical_row(graph));
    }

    // Keep one partial graph under permutations preserving target degrees,
    // outside degrees, and the prefix of vertices whose rows are complete.
    void generate() {
        std::set<Row> layer{Row{}};
        for (int u = 0; u < 11 && !layer.empty(); ++u) {
            Row cells{};
            int count = 0;
            for (int v = 0; v < 11; ++v) {
                if (v == 0 || v == u+1 || v == matched_across || degree[v] != degree[v-1]) ++count;
                cells[count-1] |= 1 << v;
            }
            std::set<Row> next;
            for (const Row& partial : layer) {
                int need = degree[u] - pop(partial[u]);
                int free = 0;
                for (int v = u+1; v < 11; ++v)
                    if (pop(partial[v]) < degree[v]) free |= 1 << v;
                if (need > pop(free)) continue;
                for (int m = free;; m = (m-1) & free) {
                    if (pop(m) == need) {
                        Row g = partial;
                        g[u] |= m;
                        for (int bits = m; bits; bits &= bits-1) g[vertex(bits)] |= 1 << u;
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
        if (v == 11) {
            if (!left) generate();
            return;
        }
        int outside = outside_degree(v);
        // Moving v across the cut increases its size by degree[v] - outside.
        for (int d = 4-outside; d <= outside+32-cut && d <= left; d += 2) {
            if (v && v != matched_across && d < degree[v-1]) continue;
            degree[v] = d;
            degrees(v+1, left-d);
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 3) throw std::runtime_error("expected cut size (30 or 32) and output file");
    const std::string value = argv[1];
    if (value != "30" && value != "32") throw std::runtime_error("invalid cut size");
    int cut = std::stoi(value);
    Search search{33-cut, cut, {}, {}};
    // The three outside vertices each have residual degree twelve.
    int outside_edges = (36-cut)/2;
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
