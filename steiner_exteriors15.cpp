// Exhaustive simultaneous certificates for exterior Steiner lines and residual redraws.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <stdexcept>
#include <unordered_map>
#include <vector>

using Mask = std::uint64_t;
using Bank = std::array<Mask, 16>;
using Graph = std::array<int, 15>;
constexpr int full = (1<<15)-1;
using Edges = std::vector<int>;  // Endpoint masks for matching edges.

int first(int mask) { return __builtin_ctz(static_cast<unsigned>(mask)); }

struct Layouts {
    std::vector<Bank> cuts = std::vector<Bank>(1<<15);
    std::array<Graph,1024> block{};
    Layouts() {
        std::mt19937 rng(15033);
        Graph order;
        std::iota(order.begin(), order.end(), 0);
        for (int i = 0; i < 1024; ++i) {
            for (int j = 14; j > 0; --j) std::swap(order[j], order[rng()%(j+1)]);
            int blocks[5]{};
            for (int j = 0; j < 15; ++j) {
                blocks[j/3] |= 1<<order[j];
                block[i][order[j]] = j/3;
            }
            auto mark = [&](int shore) { cuts[shore][i/64] |= Mask(1)<<(i%64); };
            for (int j = 0; j < 5; ++j) {
                mark(blocks[j]);
                for (int k = 0; k < j; ++k) mark(blocks[j]|blocks[k]);
            }
        }
    }
};

struct Exterior {
    const Layouts& layouts;
    Graph remaining;
    std::array<Edges,15> fixed;
    std::array<std::vector<Edges>,15> options;
    std::array<std::unordered_map<Mask,Bank>,15> cache;
    long long completions = 0, split = 0;
    std::array<const Edges*,15> selected{};

    Exterior(const Graph& residual, const Layouts& bank) : layouts(bank) {
        for (int c = 0; c < 15; ++c) {
            remaining[c] = full ^ (1<<c) ^ residual[c];
            Edges edges;
            auto pair = [&](auto&& self, int left) -> void {
                if (!left) {
                    options[c].push_back(edges);
                    return;
                }
                int u = first(left), rest = left ^ (1<<u);
                for (int choices = rest & residual[u]; choices; choices &= choices-1) {
                    int bit = choices & -choices;
                    edges.push_back((1<<u)|bit);
                    self(self, rest ^ bit);
                    edges.pop_back();
                }
            };
            pair(pair, residual[c]);
        }
    }

    const Bank& failures(int c) {
        Edges edges = fixed[c];
        std::sort(edges.begin(), edges.end());
        // At most seven edges, each encoded by two four-bit endpoints.
        Mask key = 0;
        for (int e : edges) {
            int low = first(e);
            key = (key<<8) | (low<<4) | first(e^(1<<low));
        }
        auto [it, inserted] = cache[c].try_emplace(key, Bank{});
        if (!inserted) return it->second;
        Bank& failed = it->second;
        for (const Edges& matching : options[c]) {
            Bank bad = matching_failures(c, matching);
            for (unsigned i = 0; i < bad.size(); ++i) failed[i] |= bad[i];
        }
        return failed;
    }

    Bank matching_failures(int c, const Edges& local) const {
        Edges edges = fixed[c];
        edges.insert(edges.end(), local.begin(), local.end());
        if (edges.size()!=7) throw std::runtime_error("invalid completed matching");
        Bank bad{};
        auto mark = [&](int shore) {
            for (unsigned i=0; i<bad.size(); ++i) bad[i] |= layouts.cuts[shore][i];
        };
        for (int i=0; i<7; ++i) {
            mark(edges[i]|(1<<c));
            for (int j=0; j<i; ++j)
                for (int k=0; k<j; ++k) mark(edges[i]|edges[j]|edges[k]);
        }
        return bad;
    }

    void verify_witness(int layout) const {
        // Independent of cut masks: join the blocks along actual matching edges.
        const Graph& block = layouts.block[layout];
        for (int c=0; c<15; ++c) {
            auto check = [&](const Edges& local) {
                int parts[5] = {1,2,4,8,16};
                auto join = [&](int edge) {
                    int u = first(edge), v = first(edge ^ (1<<u));
                    int merged = parts[block[u]] | parts[block[v]];
                    for (int& part : parts) if (part & merged) part = merged;
                };
                for (int edge : fixed[c]) join(edge);
                for (int edge : local) join(edge);
                if (parts[0]!=31) throw std::runtime_error("disconnected certificate");
            };
            if (selected[c]) check(*selected[c]);
            else for (const Edges& local : options[c]) check(local);
        }
    }

    void verify_tuples() {
        // Split first on colors that rule out most layouts across their options.
        // For a fixed matching of such a color many more layouts may survive.
        Graph order{}, scores{};
        std::iota(order.begin(), order.end(), 0);
        for (int c : order)
            for (Mask word : failures(c)) scores[c] += __builtin_popcountll(word);
        std::stable_sort(order.begin(), order.end(), [&](int a,int b) {return scores[a]>scores[b];});
        std::array<Bank,16> suffix{};
        suffix[15].fill(~Mask(0));
        for (int c=14; c>=0; --c) {
            const Bank& bad = failures(order[c]);
            for (unsigned i=0; i<bad.size(); ++i) suffix[c][i] = suffix[c+1][i] & ~bad[i];
        }
        auto visit = [&](auto&& self, int c, Bank common) -> void {
            for (unsigned i=0; i<common.size(); ++i)
                if (Mask success = common[i] & suffix[c][i]) {
                    verify_witness(64*i+__builtin_ctzll(success));
                    return;
                }
            if (c==15) throw std::runtime_error("uncovered matching tuple");
            int color = order[c];
            for (const Edges& local : options[color]) {
                Bank bad = matching_failures(color,local), next = common;
                for (unsigned i=0; i<next.size(); ++i) next[i] &= ~bad[i];
                selected[color] = &local;
                self(self,c+1,next);
                selected[color] = nullptr;
            }
        };
        Bank all;
        all.fill(~Mask(0));
        visit(visit,0,all);
    }

    void check_layouts() {
        Bank common;
        common.fill(~Mask(0));
        for (int c = 0; c < 15; ++c) {
            const Bank& failed = failures(c);
            for (unsigned i = 0; i < common.size(); ++i) common[i] &= ~failed[i];
        }
        ++completions;
        for (unsigned i=0; i<common.size(); ++i) {
            if (common[i]) {
                verify_witness(64*i+__builtin_ctzll(common[i]));
                return;
            }
        }
        ++split;
        verify_tuples();
    }

    void cover(int left, int unused = 0) {
        if (!left) { check_layouts(); return; }
        int best = 16, a = -1, b = -1, choices = 0;
        for (int u = 0; u < 15; ++u) {
            for (int vs = remaining[u] & ~((2<<u)-1); vs; vs &= vs-1) {
                int v = first(vs), common = remaining[u] & remaining[v];
                int size = __builtin_popcount(static_cast<unsigned>(common));
                if (!size) return;
                if (size < best) { best = size; a = u; b = v; choices = common; }
            }
        }
        if (a < 0) throw std::runtime_error("missing uncovered pair");
        // Unused isolated points of the residual graph have identical roles.
        // Fix the selected pair pointwise and keep one of its unused third points.
        int symmetric = choices & unused;
        if (symmetric) choices ^= symmetric & (symmetric-1);
        for (; choices; choices &= choices-1) {
            int c = first(choices);
            int ab = (1<<a)|(1<<b), bc = (1<<b)|(1<<c), ac = (1<<a)|(1<<c);
            remaining[a] ^= bc; remaining[b] ^= ac; remaining[c] ^= ab;
            fixed[a].push_back(bc); fixed[b].push_back(ac); fixed[c].push_back(ab);
            cover(left-3,unused & ~(ab|bc));
            fixed[a].pop_back(); fixed[b].pop_back(); fixed[c].pop_back();
            remaining[a] ^= bc; remaining[b] ^= ac; remaining[c] ^= ab;
        }
    }
};

int main(int argc, char** argv) {
    bool symmetry = argc==3 && std::string(argv[2])=="--isolate-symmetry";
    if (argc!=2 && !symmetry) throw std::runtime_error("expected graph file and optional --isolate-symmetry");
    std::ifstream in(argv[1]);
    Layouts layouts;
    std::string row;
    long long total = 0, split = 0;
    int graphs = 0, extendible = 0, impossible_local = 0;
    while (std::getline(in,row)) {
        Graph graph{};
        std::istringstream fields(row);
        int n = 0, mask;
        while (fields >> mask) {
            if (n==15 || mask<=0 || mask>full) throw std::runtime_error("invalid adjacency mask");
            graph[n++] = mask;
        }
        if (!fields.eof()) throw std::runtime_error("invalid graph row");
        int degrees = 0;
        for (int u=0; u<15; ++u) {
            if (graph[u] & (1<<u)) throw std::runtime_error("residual loop");
            for (int v=0; v<15; ++v)
                if (((graph[u]>>v) ^ (graph[v]>>u)) & 1) throw std::runtime_error("asymmetric graph");
            degrees += __builtin_popcount(static_cast<unsigned>(graph[u]));
        }
        if (degrees!=48 && degrees!=54 && degrees!=60 && degrees!=66 && degrees!=72 && degrees!=78 && degrees!=84) throw std::runtime_error("unsupported residual edge count");
        Exterior test(graph,layouts);
        ++graphs;
        if (std::any_of(test.options.begin(),test.options.end(),[](const auto& v){return v.empty();})) {
            ++impossible_local;
            continue;
        }
        test.cover(105-degrees/2, symmetry ? full ^ ((1<<n)-1) : 0);
        extendible += test.completions>0;
        total += test.completions;
        split += test.split;
    }
    if (!graphs) throw std::runtime_error("empty or missing graph file");
    if (symmetry) std::cout<<"Isolated-point symmetry reduction: ";
    std::cout<<graphs<<" graphs, "<<impossible_local<<" lack a local matching, "<<extendible
             <<" admit both local matchings and exterior lines, "<<total<<" exterior completions verified, "<<split<<" with tuple branching\n";
}
