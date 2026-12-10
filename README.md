# Shortest Path Blitz: Fastest Solver Wins

Entry for make.fun competition `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6` ($2 / 3 places, deadline 2026-12-13 07:00).

Reads one case from /input/<id>.in (N M Q, M directed edges u v w, Q queries s t) and writes exact shortest distances (or -1) to /output/<id>.out. Queries are grouped by source; each source runs heap Dijkstra with early stop once all its targets are settled. Exact integer arithmetic throughout (weights up to 1e12, paths beyond 2^53).
