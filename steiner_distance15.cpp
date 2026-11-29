// Verify witnesses for rooted colorings within fourteen changed edges of an STS(15).
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Factor = std::array<int, 15>; // The missing vertex is its own partner.
using Layout = std::array<int, 15>; // Vertex -> triple index.
using Mask = std::uint64_t;
constexpr int vertices = (1 << 15) - 1;
constexpr int budget = 14;

bool connected(const Factor& factor, const Layout& layout) {
    int components[5] = {1, 2, 4, 8, 16};
    for (int u = 0; u < 15; ++u) {
        int v = factor[u];
        if (u >= v) continue;
        int a = layout[u], b = layout[v];
        if (components[a] == components[b]) continue;
        int merged = components[a] | components[b];
        for (int& part : components)
            if (part & merged) part = merged;
    }
    return components[0] == 31;
}

struct Candidate {
    std::array<Mask, 2> edges;
    int changes;
    Mask witnesses;
};

struct Check {
    std::array<Factor, 15> base{};
    std::array<Layout, 64> layouts{};
    std::unordered_map<Mask, Mask> cache;
    long long palettes = 0, alternatives = 0;

    int distance_four = 0;

    explicit Check(const std::string& line) {
        std::array<int, 15> covered{};
        for (int i = 0; i < 15; ++i) base[i][i] = i;
        std::istringstream input(line);
        std::string token;
        while (input >> token) {
            if (token.size() != 3) throw std::runtime_error("invalid triple");
            int v[3];
            for (int i = 0; i < 3; ++i)
                v[i] = static_cast<int>(std::string("0123456789abcde").find(token[i]));
            if (!(0 <= v[0] && v[0] < v[1] && v[1] < v[2] && v[2] < 15))
                throw std::runtime_error("invalid vertices");
            for (int i = 0; i < 3; ++i) {
                int c = v[i], a = v[(i+1)%3], b = v[(i+2)%3];
                int ends = (1 << a) | (1 << b);
                if (covered[c] & ends) throw std::runtime_error("repeated partner");
                covered[c] |= ends;
                base[c][a] = b;
                base[c][b] = a;
            }
        }
        for (int c = 0; c < 15; ++c)
            if (covered[c] != (vertices ^ (1 << c))) throw std::runtime_error("missing pair");

        // Sampling supplies candidate certificates. Every accepted layout is tested.
        std::mt19937 rng(719);
        Layout order{};
        std::iota(order.begin(), order.end(), 0);
        unsigned attempts = 0;
        for (Layout& layout : layouts) {
            do {
                if (++attempts > 1000000) throw std::runtime_error("layout search limit");
                for (int j = 14; j > 0; --j) std::swap(order[j], order[rng() % (j+1)]);
                for (int i = 0; i < 15; ++i) layout[order[i]] = i / 3;
            } while (!std::all_of(base.begin(), base.end(),
                                  [&](const Factor& f) { return connected(f, layout); }));
        }
    }

    Mask witnesses(const Factor& factor) {
        Mask key = 0;
        for (int v : factor) key = (key << 4) | v;
        auto entry = cache.emplace(key, 0);
        Mask& result = entry.first->second;
        if (entry.second)
            for (int i = 0; i < 64; ++i)
                if (connected(factor, layouts[i])) result |= Mask(1) << i;
        return result;
    }

    void palette(const std::vector<int>& colors) {
        ++palettes;
        int k = static_cast<int>(colors.size());
        std::array<int, 15> neighbors{};
        for (int c : colors)
            for (int u = 0; u < 15; ++u)
                if (u != c) neighbors[u] |= 1 << base[c][u];

        std::vector<std::vector<Candidate>> options(k);
        for (int i = 0; i < k; ++i) {
            int c = colors[i];
            Factor f{};
            f[c] = c;
            auto visit = [&](auto&& self, int left, int changes) -> void {
                if (changes > budget - 2*(k-1)) return;
                if (!left) {
                    if (changes < 2) return;
                    std::array<Mask, 2> edges{};
                    for (int v = 0; v < 15; ++v) {
                        int u = f[v];
                        if (u >= v) continue;
                        int index = v*(v-1)/2 + u;
                        edges[index / 64] |= Mask(1) << (index % 64);
                    }
                    options[i].push_back({edges, changes, witnesses(f)});
                    return;
                }
                int u = __builtin_ctz(static_cast<unsigned>(left));
                int rest = left ^ (1 << u);
                for (int choices = neighbors[u] & rest; choices; choices &= choices-1) {
                    int v = __builtin_ctz(static_cast<unsigned>(choices));
                    f[u] = v;
                    f[v] = u;
                    self(self, rest ^ (1 << v), changes + (base[c][u] != v));
                }
            };
            visit(visit, vertices ^ (1 << c), 0);
            if (options[i].empty()) return;
        }

        std::sort(options.begin(), options.end(), [](const auto& a, const auto& b) {
            return a.size() < b.size();
        });
        auto combine = [&](auto&& self, int i, int changes, Mask common, Mask low, Mask high) -> void {
            if (i == k) {
                if (!common) throw std::runtime_error("recoloring lacks a certified witness");
                ++alternatives;
                distance_four += changes == 4;
                return;
            }
            for (const Candidate& f : options[i]) {
                int next = changes + f.changes;
                if (next + 2*(k-i-1) > budget) continue;
                if ((low & f.edges[0]) || (high & f.edges[1])) continue;
                self(self, i+1, next, common & f.witnesses, low | f.edges[0], high | f.edges[1]);
            }
        };
        combine(combine, 0, 0, ~Mask(0), 0, 0);
    }

    void run() {
        std::vector<int> colors;
        auto choose = [&](auto&& self, int start) -> void {
            if (colors.size() >= 2) palette(colors);
            if (colors.size() == budget/2) return;
            for (int i = start; i < 15; ++i) {
                colors.push_back(i);
                self(self, i+1);
                colors.pop_back();
            }
        };
        choose(choose, 0);
        // Four changed edges must exchange two colors on an ordinary square.
        int square_vertices = 0;
        for (int a = 0; a < 15; ++a)
            for (int b = 0; b < a; ++b)
                for (int u = 0; u < 15; ++u) {
                    int x = base[a][u], y = base[b][u];
                    if (x == u || y == u || x == b || y == a) continue;
                    square_vertices += base[b][x] == base[a][y];
                }
        if (square_vertices != 4 * distance_four)
            throw std::runtime_error("distance-four count disagrees with square count");
    }
};

int main(int argc, char** argv) {
    if (argc != 2) throw std::runtime_error("expected path to catalog");
    std::ifstream file(argv[1]);
    std::string line;
    int systems = 0;
    long long palettes = 0, alternatives = 0;
    while (std::getline(file, line)) {
        Check check(line);
        check.run();
        ++systems;
        palettes += check.palettes;
        alternatives += check.alternatives;
    }
    if (systems != 80) throw std::runtime_error("incomplete catalog");
    std::cout << systems << " systems, " << palettes << " palettes, " << alternatives
              << " nonidentity recolorings within distance " << budget << '\n';
}
