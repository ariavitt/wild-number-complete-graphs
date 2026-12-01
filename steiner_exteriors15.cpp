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

// Test cuts against all local matchings without enumerating their Cartesian
// product. The exterior lines are complete when this search is called.
struct UniformPartition {
    const Graph& residual;
    std::array<signed char,1<<15> matchable{}, cut_status{};
    std::array<Graph,15> fixed_partner{};
    std::array<int,5> blocks{};

    explicit UniformPartition(const Graph& graph) : residual(graph) { matchable[0]=1; }

    bool can_match(int points) {
        if (matchable[points]) return matchable[points]>0;
        if (!__builtin_parity(static_cast<unsigned>(points))) {
            int a=first(points), rest=points^(1<<a);
            for (int choices=residual[a]&rest; choices; choices&=choices-1) {
                if (can_match(rest^(choices&-choices))) {
                    matchable[points]=1;
                    return true;
                }
            }
        }
        matchable[points]=-1;
        return false;
    }

    bool open(int shore) {
        if (cut_status[shore]) return cut_status[shore]>0;
        // The unmatched point belongs to the shore exactly when its size is odd.
        int colors=__builtin_parity(static_cast<unsigned>(shore)) ? shore : full^shore;
        for (; colors; colors&=colors-1) {
            int c=first(colors), inside=residual[c]&shore;
            if (!can_match(inside) || !can_match(residual[c]^inside)) continue;
            bool crosses=false;
            for (int points=shore; points; points&=points-1) {
                if (fixed_partner[c][first(points)] & ~shore) {crosses=true;break;}
            }
            if (!crosses) {cut_status[shore]=-1;return false;}
        }
        cut_status[shore]=1;
        return true;
    }

    bool partition(int left,int depth) {
        if (!left) return true;
        int a=left&-left, rest=left^a;
        for (int bs=rest; bs; bs&=bs-1) {
            for (int cs=bs&(bs-1); cs; cs&=cs-1) {
                int triple=a|(bs&-bs)|(cs&-cs);
                if (!open(triple)) continue;
                int k=0;
                while (k<depth && open(triple|blocks[k])) ++k;
                if (k!=depth) continue;
                blocks[depth]=triple;
                if (partition(left^triple,depth+1)) return true;
            }
        }
        return false;
    }

    bool find(const std::array<Edges,15>& fixed) {
        cut_status.fill(0);
        for (int c=0;c<15;++c) {
            fixed_partner[c].fill(0);
            for (int pair:fixed[c]) {
                int a=first(pair), b=first(pair^(1<<a));
                fixed_partner[c][a]=1<<b;
                fixed_partner[c][b]=1<<a;
            }
        }
        return partition(full,0);
    }
};

struct Exterior {
    UniformPartition uniform;
    const Layouts& layouts;
    Graph remaining;
    std::array<Edges,15> fixed;
    std::array<std::vector<Edges>,15> options;
    std::array<std::unordered_map<Mask,Bank>,15> cache;
    bool proper;
    long long completions = 0, split = 0;
    std::array<const Edges*,15> selected{};

    Exterior(const Graph& residual, const Layouts& bank, bool proper_only) : uniform(residual), layouts(bank), proper(proper_only) {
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

    // Each residual edge has exactly one color. Propagate mandatory edges
    // and unique possible owners before trying any exterior Steiner lines.
    void prune_options(const Graph& residual) {
        for (;;) {
            std::array<Graph,15> can{}, must{};
            Graph multiple{}, available{};
            for (int c=0;c<15;++c) {
                if (options[c].empty()) return;
                must[c]=residual;
                for (const auto& local: options[c]) {
                    Graph row{};
                    for (int edge:local) {
                        int a=first(edge), b=first(edge^(1<<a));
                        row[a]|=1<<b; row[b]|=1<<a;
                    }
                    for (int a=0;a<15;++a) {can[c][a]|=row[a]; must[c][a]&=row[a];}
                }
                for (int a=0;a<15;++a) {
                    multiple[a]|=available[a]&can[c][a]; available[a]|=can[c][a];
                }
            }
            if (available!=residual) {options[0].clear();return;}
            bool changed=false;
            for (int c=0;c<15;++c) {
                Graph required{}, forbidden{};
                for (int a=0;a<15;++a) {
                    required[a]=can[c][a]&~multiple[a];
                    for (int d=0;d<15;++d) if(d!=c) forbidden[a]|=must[d][a];
                }
                int needed=0;
                for (int r:required) needed+=__builtin_popcount(unsigned(r));
                auto impossible=[&](const Edges& matching) {
                    int found=0;
                    for (int edge:matching) {
                        int a=first(edge), bit=edge^(1<<a);
                        if (forbidden[a]&bit) return true;
                        found+=bool(required[a]&bit);
                    }
                    return 2*found!=needed;
                };
                auto& domain=options[c];
                auto end=std::remove_if(domain.begin(),domain.end(),impossible);
                changed|=end!=domain.end();
                domain.erase(end,domain.end());
            }
            if (!changed) return;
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

    void verify_color(const Graph& block,int c,const Edges& local) const {
        int parts[5] = {1,2,4,8,16};
        auto join = [&](int edge) {
            int u = first(edge), v = first(edge ^ (1<<u));
            int merged = parts[block[u]] | parts[block[v]];
            for (int& part : parts) if (part & merged) part = merged;
        };
        for (int edge : fixed[c]) join(edge);
        for (int edge : local) join(edge);
        if (parts[0]!=31) throw std::runtime_error("disconnected certificate");
    }

    void verify_blocks(const Graph& block) const {
        for (int c=0;c<15;++c) {
            if (selected[c]) verify_color(block,c,*selected[c]);
            else for (const auto& local:options[c]) verify_color(block,c,local);
        }
    }

    // Any counterexample must block each candidate layout. Branch on the
    // still-compatible matching choices that disconnect one such layout.
    void verify_blockers() {
        struct Option { int color; const Edges* local; Bank bad; };
        std::vector<Option> pool;
        for (int c=0;c<15;++c) for (const auto& local:options[c])
            pool.push_back({c,&local,matching_failures(c,local)});
        Graph used{};
        auto visit = [&](auto&& self, Bank live) -> void {
            std::vector<const Option*> possible;
            std::array<int,15> sizes{};
            for (const auto& opt:pool) {
                if (selected[opt.color]) continue;
                bool clash=false;
                for (int e:*opt.local) if (used[first(e)] & (e^(e&-e))) {clash=true;break;}
                if (!clash) {possible.push_back(&opt); ++sizes[opt.color];}
            }
            for (int c=0;c<15;++c) if (!selected[c] && !sizes[c]) return;
            int layout=-1, best=static_cast<int>(possible.size())+1;
            for (unsigned word=0;word<live.size() && best;++word) {
                for (Mask bits=live[word];bits && best;bits&=bits-1) {
                    Mask bit=bits&-bits;
                    int cost=0;
                    for (const Option* opt:possible)
                        if ((opt->bad[word]&bit) && ++cost>=best) break;
                    if (cost<best) {best=cost;layout=64*word+__builtin_ctzll(bit);}
                }
            }
            if (layout<0) throw std::runtime_error("partition bank exhausted");
            // Check connectivity directly for every choice credited to this
            // layout. The remaining compatible choices each get a child.
            const Graph& blocks=layouts.block[layout];
            for (int c=0;c<15;++c) if (selected[c]) verify_color(blocks,c,*selected[c]);
            int word=layout/64;
            Mask bit=Mask(1)<<(layout%64);
            for (const Option* opt:possible) {
                if (!(opt->bad[word]&bit)) {
                    verify_color(blocks,opt->color,*opt->local);
                    continue;
                }
                auto next=live;
                for (unsigned j=0;j<next.size();++j) next[j]&=~opt->bad[j];
                selected[opt->color]=opt->local;
                for (int e:*opt->local) used[first(e)]^=e^(e&-e);
                self(self,next);
                for (int e:*opt->local) used[first(e)]^=e^(e&-e);
                selected[opt->color]=nullptr;
            }
        };
        Bank all; all.fill(~Mask(0));
        visit(visit,all);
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
                    verify_blocks(layouts.block[64*i+__builtin_ctzll(success)]);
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
        if (proper && uniform.find(fixed)) {
            Graph blocks{};
            for (int i=0;i<5;++i)
                for (int points=uniform.blocks[i];points;points&=points-1) blocks[first(points)]=i;
            verify_blocks(blocks);
            ++completions;
            return;
        }
        Bank common;
        common.fill(~Mask(0));
        for (int c = 0; c < 15; ++c) {
            const Bank& failed = failures(c);
            for (unsigned i = 0; i < common.size(); ++i) common[i] &= ~failed[i];
        }
        ++completions;
        for (unsigned i=0; i<common.size(); ++i) {
            if (common[i]) {
                verify_blocks(layouts.block[64*i+__builtin_ctzll(common[i])]);
                return;
            }
        }
        ++split;
        if (proper) verify_blockers();
        else verify_tuples();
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
    bool proper = argc==3 && std::string(argv[2])=="--proper-symmetry";
    bool symmetry = proper || (argc==3 && std::string(argv[2])=="--isolate-symmetry");
    if (argc!=2 && !symmetry) throw std::runtime_error("expected graph file and optional --isolate-symmetry or --proper-symmetry");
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
        if (degrees!=48 && degrees!=54 && degrees!=60 && degrees!=66 && degrees!=72 && degrees!=78 && degrees!=84 && degrees!=90 && degrees!=96) throw std::runtime_error("unsupported residual edge count");
        Exterior test(graph,layouts,proper);
        if (proper) test.prune_options(graph);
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
    if (proper) std::cout<<"Proper assignments and isolated-point symmetry: ";
    else if (symmetry) std::cout<<"Isolated-point symmetry reduction: ";
    std::cout<<graphs<<" graphs, "<<impossible_local
             <<(proper ? " ruled out locally, " : " lack a local matching, ")<<extendible
             <<" admit both local matchings and exterior lines, "<<total<<" exterior completions verified, "<<split<<" with tuple branching\n";
}
