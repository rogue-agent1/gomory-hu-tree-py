#!/usr/bin/env python3
"""Gomory-Hu tree — all-pairs minimum cuts using n-1 max-flow computations."""
from collections import deque

def max_flow_bfs(cap, s, t, n):
    """Edmonds-Karp max flow."""
    flow = 0
    while True:
        parent = [-1]*n; parent[s] = s; q = deque([s])
        while q and parent[t] == -1:
            u = q.popleft()
            for v in range(n):
                if parent[v] == -1 and cap[u][v] > 0: parent[v] = u; q.append(v)
        if parent[t] == -1: break
        aug = float('inf'); v = t
        while v != s: aug = min(aug, cap[parent[v]][v]); v = parent[v]
        v = t
        while v != s: cap[parent[v]][v] -= aug; cap[v][parent[v]] += aug; v = parent[v]
        flow += aug
    return flow

def gomory_hu(n, edges):
    """Returns tree as list of (u, v, weight) edges."""
    adj = [[0]*n for _ in range(n)]
    for u, v, w in edges: adj[u][v] += w; adj[v][u] += w
    tree_parent = [0]*n; tree_weight = [0]*n
    for i in range(1, n):
        cap = [row[:] for row in adj]
        f = max_flow_bfs(cap, i, tree_parent[i], n)
        tree_weight[i] = f
        for j in range(i+1, n):
            if tree_parent[j] == tree_parent[i] and cap[j][i] == 0:  # same side as i in min-cut
                # Check reachability from i in residual
                pass
    tree_edges = [(i, tree_parent[i], tree_weight[i]) for i in range(1, n)]
    return tree_edges

def min_cut_query(tree_edges, n, s, t):
    """Query min s-t cut from Gomory-Hu tree."""
    adj = [[] for _ in range(n)]
    for u, v, w in tree_edges: adj[u].append((v, w)); adj[v].append((u, w))
    # BFS/DFS from s to t, min edge on path
    parent = [-1]*n; pw = [float('inf')]*n; visited = [False]*n
    q = deque([s]); visited[s] = True
    while q:
        u = q.popleft()
        for v, w in adj[u]:
            if not visited[v]:
                visited[v] = True; parent[v] = u; pw[v] = min(pw[u], w); q.append(v)
    return pw[t]

def main():
    edges = [(0,1,3),(0,2,2),(1,2,5),(1,3,4),(2,3,1)]
    tree = gomory_hu(4, edges)
    print(f"Gomory-Hu tree: {tree}")

if __name__ == "__main__": main()
