// c++ -O3 -std=c++17 order5.cpp -o /tmp/order5 && /tmp/order5
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <vector>

using Edge = std::pair<int,int>;
using Matching = std::vector<Edge>;
using Group = std::array<int,15>;
constexpr int words = 16;
using Bits = std::array<uint64_t,words>;
struct Entry { Bits ok; uint32_t invariant; };
using Catalog = std::map<int,std::vector<Entry>>;
int layers, orbit[15][15], all;

Bits forbidden[1<<15];
uint32_t inv_bad[1<<15];
int moved(int x, int t) { return x>=5*layers ? x : (x/5)*5+(x+t)%5; }
void add_partition(Group blocks,int id,bool symmetric) {
    std::array<int,5> cuts{};
    for(int v=0;v<15;v++) cuts[blocks[v]] |= 1<<v;
    auto mark=[&](int s){
        for(int t=0;t<5;t++){
            int z=0;
            for(int v=0;v<15;v++) if(s&(1<<v)) z |= 1<<moved(v,t);
            if(symmetric) inv_bad[z] |= uint32_t(1)<<id;
            else forbidden[z][id/64] |= uint64_t(1)<<(id%64);
        }
    };
    for(int i=0;i<5;i++){
        mark(cuts[i]);
        for(int j=0;j<i;j++) mark(cuts[i]|cuts[j]);
    }
}
Entry signature(const Matching& m,int missing) {
    Entry e{}; e.ok.fill(UINT64_MAX); e.invariant=(1u<<25)-1;
    auto avoid=[&](int cut){
        e.invariant &= ~inv_bad[cut];
        for(int w=0;w<words;w++) e.ok[w] &= ~forbidden[cut][w];
    };
    int pair[7];
    for(int i=0;i<7;i++){
        pair[i]=(1<<m[i].first)|(1<<m[i].second);
        avoid(pair[i]|(1<<missing));
        for(int j=0;j<i;j++) for(int k=0;k<j;k++) avoid(pair[i]|pair[j]|pair[k]);
    }
    return e;
}
void enumerate(int free,int mask,int missing,Matching& m,Catalog& store){
    if(!free){store[mask].push_back(signature(m,missing));return;}
    int a=__builtin_ctz(free);
    int rest=free^(1<<a);
    for(int b=a+1;b<15;b++) if(rest&(1<<b)){
        int flag=orbit[a][b];
        if(!flag || (flag&mask)) continue;
        m.emplace_back(a,b);
        enumerate(rest^(1<<b),mask|flag,missing,m,store);
        m.pop_back();
    }
}
bool works(const Bits& a,const Bits& b,const Bits& c){
    for(int w=0;w<words;w++) if(a[w]&b[w]&c[w]) return true;
    return false;
}
void initialize(int count){
    layers=count;
    for(auto& row:orbit) for(int& v:row) v=0;
    for(auto& f:forbidden) f.fill(0);
    std::fill(std::begin(inv_bad),std::end(inv_bad),0);
    int labels=0;
    for(int a=0;a<15;a++) for(int b=a+1;b<15;b++){
        // With five fixed vertices, all cross-layer and fixed-fixed edges
        // are already assigned to fixed colors.
        if(layers==2 && ((a<5 && b>=5 && b<10) || a>=10)) continue;
        if(orbit[a][b]) continue;
        for(int t=0;t<5;t++){
            int x=moved(a,t), y=moved(b,t);
            orbit[x][y]=orbit[y][x]=1<<labels;
        }
        labels++;
    }
    if(labels!=7*layers) throw std::runtime_error("wrong orbit count");
    all=(1<<labels)-1;
    uint32_t state=5102026;
    for(int i=0;i<64*words;i++){
        Group perm,block;
        std::iota(perm.begin(),perm.end(),0);
        for(int j=14;j>0;j--){
            state=1664525u*state+1013904223u;
            std::swap(perm[j],perm[(state>>8)%(j+1)]);
        }
        for(int j=0;j<15;j++) block[perm[j]]=j/3;
        add_partition(block,i,false);
    }
    if(layers==3) for(int x=0;x<5;x++) for(int y=0;y<5;y++){
        Group b;
        for(int i=0;i<5;i++) b[i]=b[5+(i+x)%5]=b[10+(i+y)%5]=i;
        add_partition(b,5*x+y,true);
    }
}
void run_free(){
    initialize(3); Catalog a,b,c; Matching m;
    enumerate(32767^1,0,0,m,a);
    enumerate(32767^(1<<5),0,5,m,b);
    enumerate(32767^(1<<10),0,10,m,c);
    std::vector<const std::vector<Entry>*> lookup_b(all+1),lookup_c(all+1);
    for(auto& g:b) lookup_b[g.first]=&g.second;
    for(auto& g:c) lookup_c[g.first]=&g.second;
    uint64_t total=0,asymmetric=0;
    int minimum=25, max_bad_sum=0;
    for(auto& g:a){
        int rem=all^g.first;
        for(int sub=rem;sub;sub=(sub-1)&rem){
            auto bb=lookup_b[sub],cc=lookup_c[rem^sub];
            if(!bb || !cc) continue;
            for(auto& p:g.second) for(auto& q:*bb) for(auto& r:*cc){
                total++;
                max_bad_sum=std::max(max_bad_sum,75-__builtin_popcount(p.invariant)-__builtin_popcount(q.invariant)-__builtin_popcount(r.invariant));
                int good=__builtin_popcount(p.invariant&q.invariant&r.invariant);
                minimum=std::min(minimum,good);
                if(good) continue;
                asymmetric++;
                if(!works(p.ok,q.ok,r.ok)) throw std::runtime_error("uncovered case");
            }
        }
    }
    if(total!=547284400 || asymmetric!=0 || minimum!=6 || max_bad_sum!=23)
        throw std::runtime_error("unexpected free-action census");
    std::cout<<"three 5-cycles: "<<total<<"; requiring asymmetric partitions: "<<asymmetric<<"; minimum invariant witnesses: "<<minimum<<"; maximum summed failures: "<<max_bad_sum<<std::endl;
}

void fixed_classes(int j,int used,Bits valid,std::vector<Bits>& output){
    if(j==5){ output.push_back(valid); return; }
    std::vector<int> points;
    for(int i=0;i<5;i++) if(i!=j) points.push_back(i);
    for(int partner=1;partner<4;partner++){
        auto v=points;
        std::swap(v[1],v[partner]);
        Matching m;
        int edges=0;
        for(int t:{0,2}){
            int x=std::min(v[t],v[t+1]),y=std::max(v[t],v[t+1]);
            edges |= 1<<(5*x+y);
            m.emplace_back(10+x,10+y);
        }
        if(edges&used) continue;
        for(int i=0;i<5;i++) m.emplace_back(i,5+(i+j)%5);
        auto e=signature(m,10+j);
        auto next=valid;
        for(int w=0;w<words;w++) next[w]&=e.ok[w];
        fixed_classes(j+1,used|edges,next,output);
    }
}
void run_fixed(){
    initialize(2); Catalog a,b; Matching m;
    enumerate(32767^1,0,0,m,a);
    enumerate(32767^(1<<5),0,5,m,b);
    std::vector<Bits> fixed;
    Bits valid;valid.fill(UINT64_MAX);
    fixed_classes(0,0,valid,fixed);
    uint64_t total=0;
    for(auto& g:a){
        auto match=b.find(all^g.first);
        if(match==b.end()) continue;
        for(auto& p:g.second) for(auto& q:match->second) for(auto& f:fixed){
            if(!works(p.ok,q.ok,f)) throw std::runtime_error("uncovered fixed case");
            total++;
        }
    }
    if(total!=8294400 || fixed.size()!=6) throw std::runtime_error("unexpected fixed-point census");
    std::cout<<"two 5-cycles: "<<total<<"; K5 colorings: "<<fixed.size()<<std::endl;
}
int main(){run_free();run_fixed();}
