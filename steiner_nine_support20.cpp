// Enumerate six pair-disjoint exterior triangles with a prescribed support of nine to thirteen points.
#include "steiner_canonical_row.h"

#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

using Triangle = std::array<int, 3>;

struct Search {
    Row residual{};
    std::vector<Triangle> candidates;
    std::set<Row>& representatives;
    int support_size;
    long long families = 0;

    bool can_support_singles_and_doubles() const {
        for (int a = 0; a < 13; ++a) {
            if (!residual[a]) return false;
            for (int later = residual[a] >> (a + 1); later; later &= later - 1) {
                int b = a + 1 + vertex(later);
                int common = residual[a] & residual[b];
                if (!(common & (common - 1))) return false;
            }
        }
        return true;
    }

    void toggle(int a, int b) {
        residual[a] ^= 1 << b;
        residual[b] ^= 1 << a;
    }

    void choose(int start, int remaining, int covered) {
        if (remaining == 0) {
            if (pop(covered) == support_size) {
                ++families;
                if (support_size >= 11 && !can_support_singles_and_doubles()) return;
                representatives.insert(canonical_row(residual));
            }
            return;
        }
        if (pop(covered) + 3 * remaining < support_size) return;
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
    int support_size = 9;
    if (argc == 4 && std::string(argv[3]) == "--ten") support_size = 10;
    else if (argc == 5 && std::string(argv[3]) == "--support-size") {
        const std::string value = argv[4];
        if (value != "9" && value != "10" && value != "11" && value != "12" && value != "13")
            throw std::runtime_error("support size must be between nine and thirteen");
        support_size = std::stoi(value);
    } else if (argc != 3) {
        throw std::runtime_error("expected input supports, output graphs and optional --support-size N");
    }
    std::ifstream input(argv[1]);
    std::ofstream output(argv[2]);
    if (!input || !output) throw std::runtime_error("could not open input or output file");
    std::set<Row> representatives;
    int first;
    long long families = 0;
    while (input >> first) {
        Search search{{}, {}, representatives, support_size};
        for (int i = 0; i < 13; ++i) {
            int cycle = first;
            if (i && !(input >> cycle)) throw std::runtime_error("incomplete cycle masks");
            search.residual[i] = 8191 ^ (1 << i) ^ cycle;
        }
        std::vector<int> points(search.support_size);
        int support = 0;
        for (int& v : points) {
            if (!(input >> v) || v < 0 || v >= 13 || (support & (1 << v)))
                throw std::runtime_error("invalid support");
            support |= 1 << v;
        }
        for (int i = 0; i < search.support_size; ++i)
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
