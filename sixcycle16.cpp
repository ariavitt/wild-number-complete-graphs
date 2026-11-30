// Complete the single and double triple families simultaneously on a fixed six-cycle.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>

using Row = std::array<int,15>;
int pop(int bits) { return __builtin_popcount(static_cast<unsigned>(bits)); }
int vertex(int bits) { return __builtin_ctz(static_cast<unsigned>(bits)); }

struct Generator {
    Row cycle{}, pairs[2]{};
    std::array<bool,1<<15> lines[2]{};
    std::set<Row> graphs;
    std::array<int,18> requests{};
    int request_count = 0;

    int singles;

    explicit Generator(int count) : singles(count) {
        for (int i=0; i<6; ++i) cycle[i] = (1<<((i+1)%6)) | (1<<((i+5)%6));
    }
    static void edge(Row& g, int a, int b) { g[a] ^= 1<<b; g[b] ^= 1<<a; }
    static void tri(Row& g, int a, int b, int c) {
        edge(g,a,b); edge(g,a,c); edge(g,b,c);
    }

    void fill(int zeros, int doubles, int n) {
        int slots[2] = {zeros, doubles};
        int demand[2]{};
        for (int side=0; side<2; ++side) {
            for (int u=0; u<n; ++u) demand[side] += pop(pairs[1-side][u] & ~pairs[side][u]);
            demand[side] /= 2;
            if (demand[side] > 3*slots[side]) return;
        }
        if (!zeros && !doubles) {
            Row g = pairs[0];
            for (int u=0; u<6; ++u) g[u] |= cycle[u];
            graphs.insert(g);
            return;
        }

        // An edge present on just one side must be covered on the other side.
        // Minimize the number of branches; fresh points are named as introduced.
        int side_pick=-1, a=-1, b=-1, candidates=0, best=16;
        for (int side=0; side<2; ++side) {
            for (int u=0; u<n; ++u) {
                int outstanding = pairs[1-side][u] & ~pairs[side][u] & ~((2<<u)-1);
                for (; outstanding; outstanding &= outstanding-1) {
                    int v=vertex(outstanding);
                    int excluded = pairs[side][u] | pairs[side][v] | cycle[u] | cycle[v] | (1<<u) | (1<<v);
                    int choices = ((1<<std::min(15,n+1))-1) & ~excluded;
                    int spare = 3*slots[side] - demand[side];
                    if (!spare) choices &= pairs[1-side][u] & pairs[1-side][v];
                    if (spare==1) choices &= pairs[1-side][u] | pairs[1-side][v];
                    if (!choices) return;
                    if (pop(choices)<best) {
                        best=pop(choices); side_pick=side; a=u; b=v; candidates=choices;
                    }
                }
            }
        }
        auto extend = [&](int side,int x,int y,int z) {
            int mask=(1<<x)|(1<<y)|(1<<z);
            if (lines[1-side][mask]) return;
            tri(pairs[side],x,y,z);
            lines[side][mask]=true;
            fill(zeros-(side==0), doubles-(side==1), std::max(n,1+std::max({x,y,z})));
            lines[side][mask]=false;
            tri(pairs[side],x,y,z);
        };
        if (side_pick>=0) {
            for (;candidates;candidates&=candidates-1) extend(side_pick,a,b,vertex(candidates));
            return;
        }
        // A remaining disjoint trade has no outstanding edge to start from.
        if (zeros!=doubles) throw std::logic_error("unbalanced closed frontier");
        for (int x=0; x<std::min(n+1,15); ++x)
            for (int y=x+1; y<std::min(std::max(n,x+1)+1,15); ++y)
                for (int z=y+1; z<std::min(std::max(n,y+1)+1,15); ++z) {
                    if (((pairs[0][x]|cycle[x]) & ((1<<y)|(1<<z))) ||
                        ((pairs[0][y]|cycle[y]) & (1<<z))) continue;
                    extend(0,x,y,z);
                }
    }

    void one(int i, int previous, int n, int zeros) {
        if (i==request_count) { fill(zeros,singles-6,n); return; }
        int a=requests[i], b=(a+1)%6;
        int start=i && requests[i-1]==a ? previous+1 : 0;
        for (int v=start; v<std::min(n+1,15); ++v) {
            if (v==a || v==b || ((cycle[a]|cycle[b]|pairs[0][a]|pairs[0][b]) & (1<<v))) continue;
            edge(pairs[0],a,v); edge(pairs[0],b,v);
            one(i+1,v,std::max(n,v+1),zeros);
            edge(pairs[0],a,v); edge(pairs[0],b,v);
        }
    }
    void wedge_set(int mask) {
        for (int s : {-1,1}) for (int shift=0; shift<6; ++shift) {
            int image=0;
            for (int i=0; i<6; ++i)
                if (mask & (1<<i)) image |= 1<<((shift+s*i+6)%6);
            if (image<mask) return;
        }
        request_count=0;
        pairs[0].fill(0);
        for (int i=0; i<6; ++i) {
            if (mask & (1<<i)) edge(pairs[0],(i+5)%6,(i+1)%6);
            int demand=3-((mask>>i)&1)-((mask>>((i+1)%6))&1);
            for (int j=0;j<demand;++j) requests[request_count++]=i;
        }
        one(0,-1,6,pop(mask)+singles-18);
    }
};

int main(int argc,char** argv) {
    if (argc!=2 && argc!=3) throw std::runtime_error("expected output path and optional single-triple count");
    int singles = argc==3 ? std::stoi(argv[2]) : 16;
    if (singles!=16 && singles!=17) throw std::runtime_error("expected 16 or 17 single triples");
    Generator g(singles);
    for (int w=18-singles; w<=6; ++w) {
        for (int mask=0;mask<64;++mask) if (pop(mask)==w) g.wedge_set(mask);
        std::cout<<w<<" wedges: "<<g.graphs.size()<<" cumulative labeled graphs"<<std::endl;
    }
    std::ofstream out(argv[1]);
    for (const auto& graph:g.graphs) {
        for (int mask:graph) if (mask) out<<mask<<' ';
        out<<'\n';
    }
    if (!out) throw std::runtime_error("could not write residual graphs");
}
