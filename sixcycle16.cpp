// Complete the single and double triple families on a six-cycle or a seeded nine-edge leave.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <utility>
#include <iostream>
#include <set>
#include <sstream>
#include <stdexcept>

using Row = std::array<int,15>;
int pop(int bits) { return __builtin_popcount(static_cast<unsigned>(bits)); }
int vertex(int bits) { return __builtin_ctz(static_cast<unsigned>(bits)); }

// Refine an ordered partition of the active points, splitting a remaining
// nonsingleton cell when adjacency counts alone do not distinguish it.
Row canonical_row(const Row& graph, Row cells, int count) {
    while (true) {
        Row refined{};
        int next_count=0;
        for (int i=0; i<count; ++i) {
            std::array<std::pair<std::uint64_t,int>,15> keyed;
            int size=0;
            for (int points=cells[i]; points; points &= points-1) {
                int v=vertex(points);
                std::uint64_t key=0;
                for (int j=0; j<count; ++j) key=(key<<4) | pop(graph[v]&cells[j]);
                keyed[size++]={key,v};
            }
            std::sort(keyed.begin(),keyed.begin()+size);
            for (int j=0; j<size; ++j) {
                if (!j || keyed[j].first!=keyed[j-1].first) ++next_count;
                refined[next_count-1] |= 1<<keyed[j].second;
            }
        }
        if (next_count==count) break;
        count=next_count;
        cells=refined;
    }

    int split=-1;
    for (int i=0; i<count; ++i)
        if (pop(cells[i])>1 && (split<0 || pop(cells[i])<pop(cells[split]))) split=i;
    if (split<0) {
        Row result{};
        for (int i=0; i<count; ++i)
            for (int j=0; j<count; ++j)
                if (graph[vertex(cells[i])] & cells[j]) result[i] |= 1<<j;
        return result;
    }

    Row child=cells, best{};
    for (int i=count; i>split+1; --i) child[i]=cells[i-1];
    int tried=0;
    for (int points=cells[split]; points; points &= points-1) {
        int v=vertex(points);
        bool twin=false;
        for (int prior=tried; prior; prior &= prior-1) {
            int u=vertex(prior);
            if (!((graph[u]^graph[v]) & ~((1<<u)|(1<<v)))) twin=true;
        }
        if (twin) continue;
        child[split]=1<<v;
        child[split+1]=cells[split]^(1<<v);
        Row result=canonical_row(graph,child,count+1);
        if (!tried || result<best) best=result;
        tried |= 1<<v;
    }
    return best;
}

Row canonical_row(const Row& graph) {
    Row cells{};
    for (int i=0; i<15; ++i) if (graph[i]) cells[0] |= 1<<i;
    return canonical_row(graph,cells,1);
}

struct Generator {
    Row leave{}, pairs[2]{};
    std::array<bool,1<<15> lines[2]{};
    std::set<Row> graphs;
    std::array<int,20> requests{};
    int request_count = 0;
    Row outside_pattern{};

    int singles, leave_size = 6;

    explicit Generator(int count) : singles(count) {
        for (int i=0; i<6; ++i) leave[i] = (1<<((i+1)%6)) | (1<<((i+5)%6));
    }
    static void edge(Row& g, int a, int b) { g[a] ^= 1<<b; g[b] ^= 1<<a; }
    static void tri(Row& g, int a, int b, int c) {
        edge(g,a,b); edge(g,a,c); edge(g,b,c);
    }

    void fill(int zeros, int doubles, int n) {
        int slots[2] = {zeros, doubles};
        int demand[2]{};
        for (int side=0; side<2; ++side) {
            int required_visits=0;
            for (int u=0; u<n; ++u) {
                int degree=pop(pairs[1-side][u] & ~pairs[side][u]);
                demand[side]+=degree;
                required_visits+=(degree+1)/2;
            }
            // A triangle visits three points and covers at most two outstanding
            // incident pairs per visited point.
            if (required_visits>3*slots[side]) return;
            demand[side] /= 2;
            if (demand[side] > 3*slots[side]) return;
            if (leave_size==6 && singles==20) {
                int crossing=0;
                for (int u=0; u<6; ++u)
                    crossing+=pop(pairs[1-side][u] & ~pairs[side][u] & ~63);
                if (crossing > 2*slots[side]) return;
            }
        }
        if (!zeros && !doubles) {
            Row g = pairs[0];
            for (int u=0; u<n; ++u) g[u] |= leave[u];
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
                    int excluded = pairs[side][u] | pairs[side][v] | leave[u] | leave[v] | (1<<u) | (1<<v);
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
                    if (((pairs[0][x]|leave[x]) & ((1<<y)|(1<<z))) ||
                        ((pairs[0][y]|leave[y]) & (1<<z))) continue;
                    extend(0,x,y,z);
                }
    }

    // At this point every chosen single meets the leave. No double can
    // coincide with one of them, so the two families still to be filled
    // depend only on the occupied outside pairs and the slot counts.
    std::set<Row> frontiers;
    bool new_frontier(int n) {
        Row best{};
        bool initialized=false;
        for (int sign : {-1,1}) for (int shift=0;shift<6;++shift) {
            Row key{};
            int image[6];
            for (int v=0;v<6;++v) image[v]=(shift+sign*v+6)%6;
            for (int u=0;u<n;++u) {
                int neighbors=0;
                for (int v=0;v<6;++v)
                    if (pairs[0][u] & (1<<v)) neighbors|=1<<image[v];
                key[u<6 ? image[u] : u]=neighbors;
            }
            // All current edges have a cycle endpoint. Sorted outside rows
            // therefore specify their entire incidence graph up to relabeling.
            std::sort(key.begin()+6,key.end());
            if (!initialized || key<best) { best=key; initialized=true; }
        }
        return frontiers.insert(best).second;
    }

    void one(int i, int previous, int n, int zeros) {
        if (i==request_count) {
            if (singles!=20 || leave_size!=6 || new_frontier(n))
                fill(zeros,singles-leave_size,n);
            return;
        }
        int pair=requests[i], a=vertex(pair), b=vertex(pair&(pair-1));
        int edge_bit=1<<(b==a+1 ? a : b);
        int start=i && requests[i-1]==pair ? previous+1 : 0;
        for (int v=start; v<std::min(n+1,15); ++v) {
            if (v==a || v==b || ((leave[a]|leave[b]|pairs[0][a]|pairs[0][b]) & (1<<v))) continue;
            // Outside points with identical previous cycle-edge assignments
            // can be exchanged. Repeated requests for this pair use increasing
            // third points, so take the first of each indistinguishable group.
            bool outside=singles==20 && leave_size==6 && v>=6;
            if (outside && v>6 && outside_pattern[v]==outside_pattern[v-1]) continue;
            if (outside) outside_pattern[v]|=edge_bit;
            edge(pairs[0],a,v); edge(pairs[0],b,v);
            one(i+1,v,std::max(n,v+1),zeros);
            if (outside) outside_pattern[v]^=edge_bit;
            edge(pairs[0],a,v); edge(pairs[0],b,v);
        }
    }
    static int least_wedge_image(int mask) {
        int least=mask;
        for (int s : {-1,1}) for (int shift=0; shift<6; ++shift) {
            int image=0;
            for (int i=0; i<6; ++i)
                if (mask & (1<<i)) image |= 1<<((shift+s*i+6)%6);
            least=std::min(least,image);
        }
        return least;
    }
    void wedge_set(int mask) {
        if (mask!=least_wedge_image(mask)) return;
        frontiers.clear();
        // Each internal one-edge single uses its own cycle diameter. Every
        // remaining one-edge single needs two cross pairs supplied by doubles.
        if (18-2*pop(mask)-3 > singles-6) return;
        request_count=0;
        pairs[0].fill(0);
        for (int i=0; i<6; ++i) {
            if (mask & (1<<i)) edge(pairs[0],(i+5)%6,(i+1)%6);
            int demand=3-((mask>>i)&1)-((mask>>((i+1)%6))&1);
            for (int j=0;j<demand;++j) requests[request_count++]=(1<<i) | (1<<((i+1)%6));
        }
        one(0,-1,6,pop(mask)+singles-18);
    }

    void nine_edge_seeds(const char* path) {
        std::ifstream input(path);
        std::string line;
        leave_size=9;
        while (std::getline(input,line)) {
            std::istringstream fields(line);
            int n, zeros, pair;
            if (!(fields>>n>>zeros) || n<3 || n>15 || zeros<0 || zeros>singles)
                throw std::runtime_error("invalid seed header");
            for (Row* graph : {&leave,&pairs[0]}) {
                graph->fill(0);
                for (int i=0; i<n; ++i)
                    if (!(fields>>(*graph)[i]) || (*graph)[i]<0 || (*graph)[i]>=(1<<n))
                        throw std::runtime_error("invalid seed adjacency");
            }
            request_count=0;
            while (fields>>pair) {
                if (pair<=0 || pair>=(1<<n) || pop(pair)!=2 || request_count>=singles-zeros)
                    throw std::runtime_error("invalid requested pair");
                requests[request_count++]=pair;
            }
            if (!fields.eof()) throw std::runtime_error("invalid seed row");
            one(0,-1,n,zeros);
        }
        if (!input.eof() || graphs.empty()) throw std::runtime_error("missing or empty seed search");
    }
};

int main(int argc,char** argv) {
    bool wedge_case = argc==5 && std::string(argv[3])=="--wedges";
    if (argc<2 || (argc>4 && !wedge_case))
        throw std::runtime_error("expected output [single count [nine-edge seed file | --wedges mask]]");
    int singles = argc>=3 ? std::stoi(argv[2]) : 16;
    if (singles<16 || singles>20 || (singles>=19 && argc!=4 && !wedge_case))
        throw std::runtime_error("expected 16 to 18 singles, 19 or 20 with a nine-edge seed file or wedge mask");
    Generator g(singles);
    if (wedge_case) {
        int mask=std::stoi(argv[4]);
        if (singles<19 || mask<0 || mask>=64)
            throw std::runtime_error("invalid wedge mask");
        g.wedge_set(Generator::least_wedge_image(mask));
    } else if (argc==4) {
        g.nine_edge_seeds(argv[3]);
    } else {
        for (int w=18-singles; w<=6; ++w) {
            for (int mask=0;mask<64;++mask) if (pop(mask)==w) g.wedge_set(mask);
            std::cout<<w<<" wedges: "<<g.graphs.size()<<" cumulative labeled graphs"<<std::endl;
        }
    }
    if (singles >= 18 || argc==4) {
        std::set<Row> representatives;
        for (const Row& graph : g.graphs) representatives.insert(canonical_row(graph));
        g.graphs.swap(representatives);
        std::cout << g.graphs.size() << " residual graph classes" << std::endl;
        if (argc==4 && ((singles==18 && g.graphs.size()!=1467) ||
                        (singles==19 && g.graphs.size()!=21927) ||
                        (singles==20 && g.graphs.size()!=297946)))
            throw std::runtime_error("unexpected nine-edge residual count");
    }
    std::ofstream out(argv[1]);
    for (const auto& graph:g.graphs) {
        for (int mask:graph) if (mask) out<<mask<<' ';
        out<<'\n';
    }
    if (!out) throw std::runtime_error("could not write residual graphs");
}
