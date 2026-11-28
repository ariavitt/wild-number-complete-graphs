// Check every eligible five-triple partition and its one-swap neighborhood.
#include "third_moment15.hpp"

using Cuts = std::array<int, full + 1>;

bool repairable(const Blocks& blocks, const Cuts& closed) {
    for (int i = 0; i < 5; ++i) {
        for (int j = 0; j < i; ++j) {
            int both = blocks[i] | blocks[j];
            bool fixed_failure = closed[both] != 0;
            for (int k = 0; k < 5; ++k) {
                if (k == i || k == j) continue;
                fixed_failure |= closed[blocks[k]] != 0;
                for (int l = 0; l < k; ++l)
                    if (l != i && l != j) fixed_failure |= closed[blocks[k] | blocks[l]] != 0;
            }
            if (fixed_failure) continue;
            for (int u = blocks[i]; u; u &= u - 1) {
                for (int v = blocks[j]; v; v &= v - 1) {
                    int a = blocks[i] ^ (u & -u) ^ (v & -v), b = both ^ a;
                    if (closed[a] || closed[b]) continue;
                    bool good = true;
                    for (int k = 0; k < 5; ++k)
                        if (k != i && k != j && (closed[a | blocks[k]] || closed[b | blocks[k]]))
                            good = false;
                    if (good) return true;
                }
            }
        }
    }
    return false;
}

int main() {
    int key_count;
    if (!(std::cin >> key_count) || key_count <= 0) return 1;
    std::set<int> keys;
    for (int i = 0; i < key_count; ++i) {
        int key;
        if (!(std::cin >> key)) return 1;
        keys.insert(key);
    }
    int target, cut_count;
    while (std::cin >> target >> cut_count) {
        std::array<Factor, 15> colors;
        for (auto& color : colors)
            for (int& partner : color)
                if (!(std::cin >> partner) || partner < 0 || partner > 15) return 1;
        Cuts closed{};
        for (int i = 0; i < cut_count; ++i) {
            int mask, failures;
            if (!(std::cin >> mask >> failures) || mask < 0 || mask > full) return 1;
            closed[mask] = failures;
        }
        Blocks blocks{};
        int good = 0, eligible = 0, repaired = 0;
        auto visit = [&](auto&& self, int left, int depth, int failures) -> void {
            if ((failures & ~target) || (failures & (failures - 1))) return;
            if (!left) {
                if (!failures) { ++good; return; }
                if (keys.count(profile_key(blocks, colors[first_vertex(failures)]))) {
                    ++eligible;
                    repaired += repairable(blocks, closed);
                }
                return;
            }
            int root = left & -left;
            for (int p = left ^ root; p; p &= p - 1) {
                int x = p & -p;
                for (int q = p ^ x; q; q &= q - 1) {
                    int triple = root | x | (q & -q);
                    int bad = failures | closed[triple];
                    for (int k = 0; k < depth; ++k) bad |= closed[triple | blocks[k]];
                    blocks[depth] = triple;
                    self(self, left ^ triple, depth + 1, bad);
                }
            }
        };
        visit(visit, full, 0, 0);
        std::cout << good << ' ' << eligible << ' ' << repaired << '\n';
    }
}
