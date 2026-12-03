// Thirteen support points, with three or four of residual degree ten.
#include "steiner_canonical_row.h"
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>

struct Search {
    int core_size;
    int missing_pair;
    int cut;
    int core_mask() const { return (1<<core_size)-1; }
    Row graph{};
    std::set<Row> representatives;
    long long completions = 0;

    bool enough_triangles() const {
        for (int i = 0; i < 14; ++i)
            for (int b = graph[i] & ((1<<i)-1); b; b &= b-1)
                if (pop(graph[i] & graph[vertex(b)]) < 2) return false;
        return true;
    }

    void fill(int i, int pairs_left, int deficit, int gaining) {
        if (i == 14) {
            if (pairs_left == 0 && (cut == 32 || enough_triangles())) {
                ++completions;
                representatives.insert(canonical_row(graph));
            }
            return;
        }
        int core_neighbors = graph[i] & core_mask();
        int fixed = pop(graph[i]);
        int choices = 0;
        for (int j = i+1; j < 14; ++j)
            if (cut < 32 || pop(core_neighbors & graph[j]) >= 2) choices |= 1<<j;
        // Future vertices with identical rows can be permuted while fixing the
        // partial graph. Choose an initial segment from each such group.
        Row earlier_twins{};
        for (int j = i+1; j < 14; ++j)
            for (int k = i+1; k < j; ++k)
                if (graph[k] == graph[j]) earlier_twins[j] |= 1<<k;
        for (int m = choices; m >= 0; m = m ? (m-1)&choices : -1) {
            int added = pop(m);
            int degree = fixed+added;
            if (added <= pairs_left && degree >= 4 && degree <= 8 && degree%2 == 0 &&
                degree <= 2*pop(core_neighbors) + 32-cut) {
                bool representative = true;
                for (int b = m; b; b &= b-1)
                    if (earlier_twins[vertex(b)] & ~m) representative = false;
                if (!representative) continue;
                int next_deficit = deficit;
                int next_gaining = gaining;
                if (cut == 30) {
                    if (degree > 2*pop(core_neighbors)) {
                        if ((graph[i] & gaining) != gaining || pop(gaining) == 2) continue;
                        next_gaining |= 1<<i;
                    }
                    for (int b = m; b; b &= b-1) {
                        int common = pop(core_neighbors & graph[vertex(b)]);
                        next_deficit += common == 0 ? 3 : common == 1 ? 1 : 0;
                    }
                    if (next_deficit > 9) continue;
                }
                graph[i] |= m;
                for (int b = m; b; b &= b-1) graph[vertex(b)] |= 1<<i;
                fill(i+1, pairs_left-added, next_deficit, next_gaining);
                for (int b = m; b; b &= b-1) graph[vertex(b)] ^= 1<<i;
                graph[i] ^= m;
            }
        }
    }

    void run(const Row& missing) {
        graph = {};
        for (int v = 0; v < core_size; ++v) {
            graph[v] = core_mask() ^ (1<<v);
            if (missing_pair & (1<<v)) graph[v] &= ~missing_pair;
        }
        for (int i = 0; i < 14-core_size; ++i) {
            int v = i+core_size;
            graph[v] = core_mask() ^ missing[i];
            for (int b = graph[v]; b; b &= b-1) graph[vertex(b)] |= 1<<v;
        }
        int internal = core_size*(core_size-1)/2 - (missing_pair != 0);
        fill(core_size, 48-cut-internal, 0, 0);
    }
};

int main(int argc, char** argv) {
    if (argc != 4) throw std::runtime_error("expected core type, incidence masks and output file");
    const std::string type = argv[1];
    if (type != "four" && type != "three" && type != "three-01" && type != "three-12")
        throw std::runtime_error("invalid core type");
    int core_size = type == "four" ? 5 : 4;
    std::ifstream in(argv[2]);
    std::ofstream out(argv[3]);
    if (!in || !out) throw std::runtime_error("could not open input or output");
    Search search{core_size, type == "three-01" ? 3 : type == "three-12" ? 6 : 0,
                  type == "three" ? 30 : 32, {}, {}};
    Row missing{};
    int seeds = 0;
    while (in >> missing[0]) {
        for (int i = 1; i < 14-core_size; ++i)
            if (!(in >> missing[i])) throw std::runtime_error("incomplete seed");
        for (int i = 0; i < 14-core_size; ++i)
            if (missing[i] < 0 || missing[i] > search.core_mask()) throw std::runtime_error("invalid mask");
        search.run(missing);
        ++seeds;
    }
    if (!in.eof() || !seeds) throw std::runtime_error("invalid seed file");
    for (const Row& g : search.representatives) {
        for (int i = 0; i < 14; ++i) out << (i ? " " : "") << g[i];
        out << '\n';
    }
    out.close();
    if (!out) throw std::runtime_error("failed to write graphs");
    std::cout << seeds << " seeds, " << search.completions << " completions before canonicalization, "
              << search.representatives.size() << " residual classes\n";
}
