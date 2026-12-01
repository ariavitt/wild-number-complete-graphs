#pragma once

#include <algorithm>
#include <array>
#include <cstdint>
#include <utility>

using Row = std::array<int,15>;
inline int pop(int bits) { return __builtin_popcount(static_cast<unsigned>(bits)); }
inline int vertex(int bits) { return __builtin_ctz(static_cast<unsigned>(bits)); }

// Refine an ordered partition of the active points, splitting a remaining
// nonsingleton cell when adjacency counts alone do not distinguish it.
inline Row canonical_row(const Row& graph, Row cells, int count) {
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

inline Row canonical_row(const Row& graph) {
    Row cells{};
    for (int i=0; i<15; ++i) if (graph[i]) cells[0] |= 1<<i;
    return canonical_row(graph,cells,1);
}
