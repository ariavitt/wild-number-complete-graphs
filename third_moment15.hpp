// Integer counts for a third factor, conditional on two specified colors failing.
#pragma once
#include <algorithm>
#include <array>
#include <iostream>
#include <limits>
#include <set>
#include <stdexcept>
#include <vector>

using Blocks = std::array<int, 5>;
using Factor = std::array<int, 16>;
constexpr int full = (1 << 15) - 1;

inline int first_vertex(int mask) { return __builtin_ctz(static_cast<unsigned>(mask)); }

class CutCounts {
    std::array<int, full + 1> triples{}, sixes{}, frequency{};
    std::vector<int> intersections;
    int num_sixes = 0;

public:
    CutCounts() {
        int num_triples = 0;
        for (int mask = 0; mask <= full; ++mask) {
            int size = __builtin_popcount(static_cast<unsigned>(mask));
            if (size == 3) triples[mask] = num_triples++;
            if (size == 6) sixes[mask] = num_sixes++;
        }
        intersections.resize(num_triples * num_sixes);
    }

    void add(const Blocks& blocks) {
        for (int i = 0; i < 5; ++i) {
            ++frequency[blocks[i]];
            for (int j = 0; j < i; ++j) ++frequency[blocks[i] | blocks[j]];
            int row = triples[blocks[i]] * num_sixes;
            for (int j = 0; j < 5; ++j) {
                if (j == i) continue;
                for (int k = 0; k < j; ++k)
                    if (k != i) ++intersections[row + sixes[blocks[j] | blocks[k]]];
            }
        }
    }

    int failures(const std::array<int, 7>& edges, int omitted) const {
        int total = 0;
        for (int i = 0; i < 7; ++i) {
            int triple = edges[i] | (1 << omitted);
            total += frequency[triple];
            for (int j = 0; j < i; ++j)
                for (int k = 0; k < j; ++k)
                    total += frequency[edges[i] | edges[j] | edges[k]];
            // When three cuts are closed, the matching splits as 1+3+3
            // edges. Select the six-set containing the first available edge.
            int anchor = (i == 0 ? 1 : 0);
            int row = triples[triple] * num_sixes;
            for (int j = anchor + 1; j < 7; ++j) {
                if (j == i) continue;
                for (int k = j + 1; k < 7; ++k) {
                    if (k == i) continue;
                    total -= 2 * intersections[row + sixes[edges[anchor] | edges[j] | edges[k]]];
                }
            }
        }
        return total;
    }
};

int profile_key(const Blocks& blocks, const Factor& color) {
    std::array<int, 15> part{};
    for (int i = 0; i < 5; ++i)
        for (int mask = blocks[i]; mask; mask &= mask - 1) part[first_vertex(mask)] = i;
    int key = 0;
    for (int u = 0; u < 15; ++u) {
        if (color[u] <= u || color[u] == 15) continue;
        int lo = std::min(part[u], part[color[u]]), hi = std::max(part[u], part[color[u]]);
        int cell = 4 * lo - lo * (lo - 1) / 2 + hi;
        key += 1 << (2 * cell);
    }
    return key;
}

// A pair type is determined by the cycle lengths and the length at vertex 15.
using PairPrices = std::array<int, 11>;

int pair_type(const Factor& a, const Factor& b) {
    int seen = 0, marked = 0;
    std::array<int, 17> cycles{};
    for (int start = 15; start >= 0; --start) {
        if (seen & (1 << start)) continue;
        int u = start, length = 0;
        do {
            seen |= 1 << u;
            u = (length % 2 == 0 ? a : b)[u];
            ++length;
        } while (u != start);
        ++cycles[length];
        if (start == 15) marked = length;
    }
    if (cycles[16]) return 0;
    if (cycles[12]) return marked == 4 ? 1 : 2;
    if (cycles[10]) return marked == 6 ? 3 : 4;
    if (cycles[8] == 2) return 5;
    if (cycles[8]) return marked == 4 ? 6 : 7;
    if (cycles[6] == 2) return marked == 4 ? 8 : 9;
    if (cycles[4] == 4) return 10;
    throw std::logic_error("unexpected alternating cycles");
}

struct ThirdCounts {
    CutCounts all, selected;
    int selected_pairs = 0;

    void add(const Blocks& blocks, const Factor& first, const std::set<int>& keys) {
        all.add(blocks);
        if (keys.count(profile_key(blocks, first))) {
            selected.add(blocks);
            ++selected_pairs;
        }
    }

    void report(const Factor& a, const Factor& b, int pair_count, const PairPrices* prices) const {
        int weight[16][16]{}, total_weight = 0;
        for (int u = 0; u < 16; ++u) {
            for (int v = u + 1; v < 16; ++v) {
                int w;
                if (!(std::cin >> w)) throw std::logic_error("missing edge weight");
                weight[u][v] = weight[v][u] = w;
                if (a[u] != v && b[u] != v) total_weight += w;
            }
        }
        int slack = 0, selected_bound = 0;
        int total_residual = 0;
        const int ab = pair_type(a, b);
        Factor c{};
        std::array<int, 7> edges{};
        for (int omitted = 0; omitted < 15; ++omitted) {
            if (a[15] == omitted || b[15] == omitted) continue;
            int best = 0;
            int max_residual = std::numeric_limits<int>::min();
            c[omitted] = 15;
            c[15] = omitted;
            auto visit = [&](auto&& self, int left, int depth, int cost) -> void {
                if (!left) {
                    int count = all.failures(edges, omitted);
                    int restricted = selected.failures(edges, omitted);
                    if (restricted < 0 || restricted > count || count > pair_count)
                        throw std::logic_error("inconsistent triple count");
                    if (prices) {
                        int correction = 2 * (*prices)[ab] - (*prices)[pair_type(a, c)]
                                         - (*prices)[pair_type(b, c)];
                        int score = 10 * count + 21 * restricted + correction;
                        max_residual = std::max(max_residual, 8 * score - cost);
                    }
                    slack = std::max(slack, 8 * count - cost);
                    best = std::max(best, restricted);
                    return;
                }
                int u = first_vertex(left), rest = left ^ (1 << u);
                for (int partners = rest; partners; partners &= partners - 1) {
                    int v = first_vertex(partners);
                    if (a[u] == v || b[u] == v) continue;
                    c[u] = v;
                    c[v] = u;
                    edges[depth] = (1 << u) | (1 << v);
                    self(self, rest ^ (1 << v), depth + 1, cost + weight[u][v]);
                }
            };
            visit(visit, full ^ (1 << omitted), 0, weight[omitted][15]);
            if (prices) {
                if (max_residual == std::numeric_limits<int>::min())
                    throw std::logic_error("no third factor for an allowed omitted vertex");
                total_residual += max_residual;
            }
            selected_bound += best;
        }
        if (prices) {
            int numerator = total_weight + total_residual;
            int bound = numerator / 8 - (numerator % 8 < 0);
            std::cout << ab << ' ' << pair_count << ' ' << selected_pairs << ' ' << bound << '\n';
            return;
        }
        std::cout << pair_count << ' ' << (total_weight + 13 * slack) / 8 << ' '
                  << selected_pairs << ' ' << selected_bound << '\n';
    }
};
