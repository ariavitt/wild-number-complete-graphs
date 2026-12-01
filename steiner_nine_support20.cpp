// Enumerate six pair-disjoint exterior triangles with a prescribed nine-point support.
#include "steiner_canonical_row.h"

#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Triangle = std::array<int, 3>;

struct Search {
    Row residual{};
    std::vector<Triangle> candidates;
    std::set<Row>& representatives;
    long long families = 0;

    void toggle(int a, int b) {
        residual[a] ^= 1 << b;
        residual[b] ^= 1 << a;
    }

    void choose(int start, int remaining, int covered) {
        if (remaining == 0) {
            if (pop(covered) == 9) {
                ++families;
                representatives.insert(canonical_row(residual));
            }
            return;
        }
        if (pop(covered) + 3 * remaining < 9) return;
        for (int i = start; i + remaining <= static_cast<int>(candidates.size()); ++i) {
            auto [a, b, c] = candidates[i];
            if (!(residual[a] & (1 << b)) || !(residual[a] & residual[b] & (1 << c))) continue;
            toggle(a,b); toggle(a,c); toggle(b,c);
            choose(i + 1, remaining - 1, covered | (1 << a) | (1 << b) | (1 << c));
            toggle(a,b); toggle(a,c); toggle(b,c);
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 3) throw std::runtime_error("expected input supports and output graphs");
    std::ifstream input(argv[1]);
    std::ofstream output(argv[2]);
    if (!input || !output) throw std::runtime_error("could not open input or output file");
    std::set<Row> representatives;
    int first;
    long long families = 0;
    while (input >> first) {
        Search search{{}, {}, representatives};
        for (int i = 0; i < 13; ++i) {
            int cycle = first;
            if (i && !(input >> cycle)) throw std::runtime_error("incomplete cycle masks");
            search.residual[i] = 8191 ^ (1 << i) ^ cycle;
        }
        std::array<int, 9> points{};
        int support = 0;
        for (int& v : points) {
            if (!(input >> v) || v < 0 || v >= 13 || (support & (1 << v)))
                throw std::runtime_error("invalid support");
            support |= 1 << v;
        }
        for (int i = 0; i < 9; ++i)
            for (int j = 0; j < i; ++j)
                for (int k = 0; k < j; ++k)
                    search.candidates.push_back({points[i], points[j], points[k]});
        search.choose(0, 6, 0);
        families += search.families;
    }
    if (!input.eof() || !families) throw std::runtime_error("invalid or empty input");
    for (const Row& graph : representatives) {
        for (int i = 0; i < 13; ++i) output << (i ? " " : "") << graph[i];
        output << '\n';
    }
    output.close();
    if (!output) throw std::runtime_error("failed to write graphs");
    std::cout << families << " triangle families, " << representatives.size() << " residual classes\n";
}
