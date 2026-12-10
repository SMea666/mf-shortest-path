import os
from heapq import heappush, heappop

# Single-source shortest paths: queries grouped by source, heap Dijkstra with
# early stop once every target of that source is settled.
p = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
f = os.listdir(p)[0]
nums = list(map(int, open(p + "/" + f, "rb").read().split()))
it = iter(nums)
N = next(it); M = next(it); Q = next(it)
adj = [[] for _ in range(N)]
for _ in range(M):
    u = next(it); v = next(it); w = next(it)
    adj[u].append((v, w))
queries = []
by_source = {}
for i in range(Q):
    s = next(it); t = next(it)
    queries.append((s, t))
    by_source.setdefault(s, []).append(i)

ans = [-1] * Q
INF = 10 ** 30
for s, idxs in by_source.items():
    targets = {queries[i][1] for i in idxs}
    if s in targets:
        for i in idxs:
            if queries[i][1] == s:
                ans[i] = 0
        targets.discard(s)
        if not targets:
            continue
    dist = [INF] * N
    dist[s] = 0
    heap = [(0, s)]
    remaining = len(targets)
    while heap and remaining:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        if u in targets:
            remaining -= 1
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    for i in idxs:
        t = queries[i][1]
        if t != s:
            ans[i] = dist[t] if dist[t] != INF else -1

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(out + "/" + f[:-3] + ".out", "w") as fh:
    fh.write("\n".join(map(str, ans)) + "\n")
