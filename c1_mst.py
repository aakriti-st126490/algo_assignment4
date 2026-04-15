import heapq
from collections import defaultdict

def build_undirected_graph():
    graph = defaultdict(list)

    edges = [
        ("A", "B", 7),
        ("A", "C", 2),
        ("B", "C", 5),
        ("B", "D", 6),
        ("C", "D", 4)
    ]

    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))  # undirected

    return graph


def prim(graph, start):
    visited = set([start])
    edges = []
    mst = []
    total_cost = 0

    # push all edges from start
    for v, w in graph[start]:
        heapq.heappush(edges, (w, start, v))

    while edges:
        w, u, v = heapq.heappop(edges)

        if v in visited:
            continue

        # include edge in MST
        visited.add(v)
        mst.append((u, v, w))
        total_cost += w

        # push new edges
        for next_v, next_w in graph[v]:
            if next_v not in visited:
                heapq.heappush(edges, (next_w, v, next_v))

    return mst, total_cost


# Run
graph = build_undirected_graph()
mst, cost = prim(graph, "A")

print("MST Edges:")
for u, v, w in mst:
    print(f"{u} - {v}: {w}")

print("\nTotal Cost:", cost)