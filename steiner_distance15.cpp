// Verify witnesses for rooted colorings within fifteen changed edges of an STS(15).
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Factor = std::array<int, 15>; // The missing vertex is its own partner.
using Layout = std::array<int, 15>; // Vertex -> triple index.
using Mask = std::uint64_t;
constexpr int vertices = (1 << 15) - 1;
constexpr int budget = 15;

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

    int stability_radius(int& survivors_at_27) const {
        // Record every one- and two-block cut closed by an original color.
        std::array<bool,vertices+1> forbidden{};
        std::array<int,7> edges{};
        for (int c=0; c<15; ++c) {
            int n=0;
            for (int v=0; v<15; ++v)
                if (v<base[c][v]) edges[n++] = (1<<v)|(1<<base[c][v]);
            if (n!=7) throw std::logic_error("expected seven matching edges");
            for (int i=0; i<7; ++i) {
                forbidden[edges[i]|(1<<c)] = true;
                for (int j=0; j<i; ++j)
                    for (int k=0; k<j; ++k) forbidden[edges[i]|edges[j]|edges[k]] = true;
            }
        }

        std::array<int,vertices+1> frequency{};
        std::array<int,5> blocks{};
        int total=0;
        auto partition = [&](auto&& self,int left,int depth) -> void {
            if (!left) {
                ++total;
                for (int i=0; i<5; ++i) {
                    ++frequency[blocks[i]];
                    for (int j=0; j<i; ++j) ++frequency[blocks[i]|blocks[j]];
                }
                return;
            }
            int a=left & -left;
            for (int bs=left^a; bs; bs &= bs-1)
                for (int cs=bs&(bs-1); cs; cs &= cs-1) {
                    int t=a|(bs & -bs)|(cs & -cs);
                    if (forbidden[t]) continue;
                    bool ok=true;
                    for (int j=0; j<depth; ++j) if (forbidden[t|blocks[j]]) ok=false;
                    if (ok) {
                        blocks[depth]=t;
                        self(self,left^t,depth+1);
                    }
                }
        };
        partition(partition,vertices,0);

        // dp[b] upper-bounds lost layouts for the colors processed so far,
        // allowing up to b changed edges. Multiple closed cuts may overcount.
        std::array<int,106> dp{};
        for (int c=0; c<15; ++c) {
            std::array<int,8> worst{};
            int count=0;
            auto match = [&](auto&& self,int left,int n,int cost,int bill) -> void {
                if (!left) {
                    ++count;
                    worst[cost]=std::max(worst[cost],bill);
                    return;
                }
                int a=__builtin_ctz(static_cast<unsigned>(left));
                int rest=left^(1<<a);
                for (int bs=rest; bs; bs &= bs-1) {
                    int b=__builtin_ctz(static_cast<unsigned>(bs));
                    int e=(1<<a)|(1<<b), extra=frequency[e|(1<<c)];
                    for (int j=0; j<n; ++j)
                        for (int k=0; k<j; ++k) extra+=frequency[e|edges[j]|edges[k]];
                    edges[n]=e;
                    self(self,rest^(1<<b),n+1,cost+(base[c][a]!=b),bill+extra);
                }
            };
            match(match,vertices^(1<<c),0,0,0);
            if (count!=135135 || worst[0]!=0) throw std::logic_error("invalid matching count or bill");
            auto next=dp;
            for (int k=2; k<=7; ++k)
                for (int b=k; b<=105; ++b) next[b]=std::max(next[b],dp[b-k]+worst[k]);
            dp=next;
        }
        survivors_at_27=total-dp[27];
        int radius=0;
        while (radius<105 && dp[radius+1]<total) ++radius;
        return radius;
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

using Line = std::array<int, 3>;
using Pattern = std::vector<Line>;

struct RedrawCheck {
    Check& check;
    std::array<std::array<int, 15>, 15> line_id{};
    std::set<Mask> checked;
    long long embeddings = 0;

    explicit RedrawCheck(Check& base_check) : check(base_check) {
        int index = 0;
        for (int a = 0; a < 15; ++a)
            for (int b = a+1; b < 15; ++b) {
                int c = check.base[a][b];
                if (c <= b) continue;
                for (int u : {a,b,c}) for (int v : {a,b,c})
                    if (u != v) line_id[u][v] = index;
                ++index;
            }
        if (index != 35) throw std::runtime_error("invalid system size");
    }

    void verify_image(Mask lines) {
        ++embeddings;
        if (!checked.insert(lines).second) return;
        std::array<int, 15> neighbors{};
        for (int u = 0; u < 15; ++u)
            for (int v = 0; v < 15; ++v)
                if (u != v && (lines & (Mask(1) << line_id[u][v])))
                    neighbors[u] |= 1 << v;

        // Allow independent choices for each color, including incompatible ones.
        // A common layout in every tuple proves the result for proper redraws.
        std::vector<std::vector<Mask>> options;
        for (int c = 0; c < 15; ++c) {
            if (!neighbors[c]) continue;
            Factor f = check.base[c];
            std::set<Mask> choices;
            auto match = [&](auto&& self, int left) -> void {
                if (!left) {
                    choices.insert(check.witnesses(f));
                    return;
                }
                int u = __builtin_ctz(static_cast<unsigned>(left));
                int rest = left ^ (1 << u);
                for (int partners = neighbors[u] & rest; partners; partners &= partners-1) {
                    int v = __builtin_ctz(static_cast<unsigned>(partners));
                    f[u] = v;
                    f[v] = u;
                    self(self, rest ^ (1 << v));
                }
            };
            match(match, neighbors[c]);
            if (choices.empty()) throw std::runtime_error("missing base matching");
            options.emplace_back(choices.begin(), choices.end());
        }
        std::vector<Mask> suffix(options.size()+1, ~Mask(0));
        for (int i = int(options.size())-1; i >= 0; --i) {
            suffix[i] = suffix[i+1];
            for (Mask m : options[i]) suffix[i] &= m;
        }
        auto visit = [&](auto&& self, unsigned i, Mask common) -> void {
            if (common & suffix[i]) return;
            if (!common) throw std::runtime_error("uncovered matching tuple");
            for (Mask m : options.at(i)) self(self, i+1, common & m);
        };
        visit(visit, 0, ~Mask(0));
    }

    void embed(const Pattern& pattern) {
        // Process a line as soon as two of its points are known, forcing the third.
        // Store this order once. It is independent of the target system.
        std::vector<Line> steps;
        int known = 0;
        Pattern remaining = pattern;
        while (!remaining.empty()) {
            auto known_count = [&](Line t) {
                int count = 0;
                for (int x : t) count += (known >> x) & 1;
                return count;
            };
            auto it = std::max_element(remaining.begin(), remaining.end(),
                [&](Line a, Line b) { return known_count(a) < known_count(b); });
            Line t = *it;
            remaining.erase(it);
            std::stable_sort(t.begin(), t.end(), [&](int x, int y) {
                return ((known >> x) & 1) > ((known >> y) & 1);
            });
            for (int x : t) known |= 1 << x;
            steps.push_back(t);
        }
        Factor image;
        image.fill(-1);
        auto visit = [&](auto&& self, unsigned i, int used, Mask lines) -> void {
            if (i == steps.size()) {
                verify_image(lines);
                return;
            }
            auto [a,b,c] = steps[i];
            for (int point : {a,b}) {
                if (image[point] >= 0) continue;
                for (int free = vertices ^ used; free; free &= free-1) {
                    int v = __builtin_ctz(static_cast<unsigned>(free));
                    image[point] = v;
                    self(self, i, used | (1 << v), lines);
                }
                image[point] = -1;
                return;
            }
            int x = image[a], y = image[b], z = check.base[x][y];
            Mask next = lines | (Mask(1) << line_id[x][y]);
            if (image[c] >= 0) {
                if (image[c] == z) self(self, i+1, used, next);
            } else if (!(used & (1 << z))) {
                image[c] = z;
                self(self, i+1, used | (1 << z), next);
                image[c] = -1;
            }
        };
        visit(visit, 0, 0, 0);
    }
};

int main(int argc, char** argv) {
    if (argc != 2 && argc != 3) throw std::runtime_error("expected catalog and optional redraw patterns");
    std::vector<Pattern> patterns;
    bool stability = argc == 3 && std::string(argv[2]) == "--stability";
    int radius = 105, minimum_survivors = 1401400;
    if (argc == 3 && !stability) {
        std::ifstream input(argv[2]);
        std::string row;
        while (std::getline(input, row)) {
            Pattern pattern;
            std::istringstream stream(row);
            std::string token;
            while (stream >> token) {
                if (token.size() != 3) throw std::runtime_error("bad pattern line");
                Line t;
                for (int j = 0; j < 3; ++j)
                    t[j] = int(std::string("0123456789abcde").find(token[j]));
                if (!(0 <= t[0] && t[0] < t[1] && t[1] < t[2] && t[2] < 15))
                    throw std::runtime_error("invalid pattern point");
                pattern.push_back(t);
            }
            if (pattern.size() < 9 || pattern.size() > 10) throw std::runtime_error("expected nine or ten lines");
            patterns.push_back(pattern);
        }
        if (patterns.empty()) throw std::runtime_error("missing redraw patterns");
    }
    long long images = 0, embeddings = 0;
    std::ifstream file(argv[1]);
    std::string line;
    int systems = 0;
    long long palettes = 0, alternatives = 0;
    while (std::getline(file, line)) {
        Check check(line);
        if (stability) {
            int survivors;
            radius = std::min(radius, check.stability_radius(survivors));
            minimum_survivors = std::min(minimum_survivors, survivors);
        }
        else if (patterns.empty()) check.run();
        else {
            RedrawCheck redraw(check);
            for (const auto& pattern : patterns) redraw.embed(pattern);
            images += redraw.checked.size();
            embeddings += redraw.embeddings;
        }
        ++systems;
        palettes += check.palettes;
        alternatives += check.alternatives;
    }
    if (systems != 80) throw std::runtime_error("incomplete catalog");
    if (stability) {
        if (radius < 27) throw std::runtime_error("stability bound below 27");
        std::cout<<systems<<" systems, uniform certified radius "<<radius<<", at least "<<minimum_survivors<<" surviving layouts at distance 27\n";
        return 0;
    }
    if (!patterns.empty()) {
        std::cout << systems << " systems, " << patterns.size() << " patterns, "
                  << embeddings << " embeddings, " << images << " distinct images across bases\n";
        return 0;
    }
    std::cout << systems << " systems, " << palettes << " palettes, " << alternatives
              << " nonidentity recolorings within distance " << budget << '\n';
}
