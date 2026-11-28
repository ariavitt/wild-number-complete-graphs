// Enumerate five-triple partitions for two edge-disjoint factors of K16.
#include <algorithm>
#include <array>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Factor = std::array<int, 16>;
constexpr int full = (1 << 15) - 1;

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

Counts count(const Factor& a, const Factor& b) {
    auto ca = closed(a), cb = closed(b);
    std::array<int, 5> blocks{};
    Counts counts;
    auto visit = [&](auto&& self, int left, int depth, bool bad_a, bool bad_b) -> void {
        if (!left) {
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
    return counts;
}

int main() {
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
            auto c = count(a,b);
            minimum = std::min(minimum, c.both);
            if (c.total != 1401400 || c.first != 191800 || c.first != c.second)
                throw std::logic_error("partition or marginal mismatch");
            for (int l : lengths) std::cout << l << ' ';
            std::cout << "| " << marked << " | " << c.first << " | " << c.both << '\n';
        }
    }
    if (minimum != 23456)
        throw std::logic_error("two-color minimum mismatch");
}
