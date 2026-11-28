// Enumerate five-triple partitions for two edge-disjoint factors of K16.
#include <algorithm>
#include <array>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

#include "third_moment15.hpp"
#include <string>

int direct_failures(const Factor& a, const std::set<int>& keys, const Blocks& blocks, const std::array<bool, full+1>& third_closed,
                    int& selected) {
    for (int i = 0; i < 5; ++i) {
        bool failed = third_closed[blocks[i]];
        for (int j = 0; j < i; ++j) failed |= third_closed[blocks[i] | blocks[j]];
        if (failed) {
            selected += keys.count(profile_key(blocks, a));
            return 1;
        }
    }
    return 0;
}

std::array<bool, full + 1> closed(const Factor& partner) {
    std::array<bool, full + 1> result{};
    for (int mask = 0; mask <= full; ++mask) {
        bool ok = true;
        for (int v = 0; v < 15 && ok; ++v)
            if ((mask >> v & 1) && partner[v] != 15)
                ok = (mask >> partner[v] & 1);
        result[mask] = ok;
    }
    return result;
}

struct Counts {
    int total = 0, first = 0, second = 0, both = 0;
};

Counts count(const Factor& a, const Factor& b, ThirdCounts* third, const std::set<int>& keys) {
    auto ca = closed(a), cb = closed(b);
    std::array<int, 5> blocks{};
    Counts counts;
    Factor example{};
    std::array<int, 7> sample_edges{};
    int omitted = -1, direct_all = 0, direct_selected = 0;
    std::array<bool, full + 1> third_closed{};
    if (third) {
        auto complete = [&](auto&& self, int left) -> bool {
            if (!left) return true;
            int u = first_vertex(left), rest = left ^ (1 << u);
            for (int partners = rest; partners; partners &= partners - 1) {
                int v = first_vertex(partners);
                if (a[u] == v || b[u] == v) continue;
                example[u] = v;
                example[v] = u;
                if (self(self, rest ^ (1 << v))) return true;
            }
            return false;
        };
        if (!complete(complete, (1 << 16) - 1)) throw std::logic_error("no sample factor");
        third_closed = closed(example);
        omitted = example[15];
        int pos = 0;
        for (int u = 0; u < 15; ++u)
            if (u < example[u] && example[u] < 15)
                sample_edges[pos++] = (1 << u) | (1 << example[u]);
    }
    auto visit = [&](auto&& self, int left, int depth, bool bad_a, bool bad_b) -> void {
        if (!left) {
            if (third && bad_a && bad_b) {
                third->add(blocks, a, keys);
                direct_all += direct_failures(a, keys, blocks, third_closed, direct_selected);
            }
            ++counts.total;
            counts.first += bad_a;
            counts.second += bad_b;
            counts.both += bad_a && bad_b;
            return;
        }
        int root = left & -left;
        for (int choices = left ^ root; choices; choices &= choices - 1) {
            int x = choices & -choices;
            for (int rest = choices ^ x; rest; rest &= rest - 1) {
                int triple = root | x | (rest & -rest);
                bool fa = bad_a || ca[triple], fb = bad_b || cb[triple];
                for (int j = 0; j < depth && !(fa && fb); ++j) {
                    fa |= ca[triple | blocks[j]];
                    fb |= cb[triple | blocks[j]];
                }
                blocks[depth] = triple;
                self(self, left ^ triple, depth + 1, fa, fb);
            }
        }
    };
    visit(visit, full, 0, false, false);
    if (third && (third->all.failures(sample_edges, omitted) != direct_all ||
                  third->selected.failures(sample_edges, omitted) != direct_selected))
        throw std::logic_error("direct cut test differs from inclusion-exclusion");
    return counts;
}

int main(int argc, char** argv) {
    bool joint = argc == 2 && std::string(argv[1]) == "--joint-moment";
    bool moments = joint || (argc == 2 && std::string(argv[1]) == "--third-moment");
    if (argc != 1 && !moments) throw std::logic_error("unexpected argument");
    std::set<int> keys;
    if (moments) {
        int n, key;
        if (!(std::cin >> n) || n <= 0) throw std::logic_error("missing profiles");
        for (int i = 0; i < n; ++i) {
            if (!(std::cin >> key)) throw std::logic_error("missing profile key");
            keys.insert(key);
        }
    }
    PairPrices prices{};
    if (joint) {
        for (int& price : prices)
            if (!(std::cin >> price)) throw std::logic_error("missing pair-type price");
    }
    std::vector<std::vector<int>> types{{16},{12,4},{10,6},{8,8},{8,4,4},{6,6,4},{4,4,4,4}};
    int minimum = 1401400;
    for (const auto& lengths : types) {
        for (int marked : std::set<int>(lengths.begin(), lengths.end())) {
            Factor a{}, b{};
            int root = 0;
            for (int length : lengths) {
                if (length == marked) break;
                root += length;
            }
            int offset = 0;
            for (int length : lengths) {
                auto label = [&](int i) {
                    int v = offset + i % length;
                    return v == root ? 15 : (v == 15 ? root : v);
                };
                for (int i = 0; i < length; ++i) {
                    auto& factor = i % 2 ? b : a;
                    int u = label(i), v = label(i + 1);
                    factor[u] = v;
                    factor[v] = u;
                }
                offset += length;
            }
            if (moments) {
                ThirdCounts third;
                auto c = count(a, b, &third, keys);
                third.report(a, b, c.both, joint ? &prices : nullptr);
                continue;
            }
            auto c = count(a, b, nullptr, keys);
            minimum = std::min(minimum, c.both);
            if (c.total != 1401400 || c.first != 191800 || c.first != c.second)
                throw std::logic_error("partition or marginal mismatch");
            for (int l : lengths) std::cout << l << ' ';
            std::cout << "| " << marked << " | " << c.first << " | " << c.both << '\n';
        }
    }
    if (!moments && minimum != 23456)
        throw std::logic_error("two-color minimum mismatch");
}
