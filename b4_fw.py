from collections import defaultdict
import heapq   # if reused from B3

def floyd_warshall(nodes, edges):
    # Step 1: Initialize distance matrix
    dist = {i: {j: float('inf') for j in nodes} for i in nodes}
    next_node = {i: {j: None for j in nodes} for i in nodes}

    # Distance to self = 0
    for node in nodes:
        dist[node][node] = 0

    # Add edges
    for u, v, w in edges:
        dist[u][v] = w
        next_node[u][v] = v

    # Step 2: Main algorithm
    for k in nodes:
        for i in nodes:
            for j in nodes:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    next_node[i][j] = next_node[i][k]

    # Step 3: Detect negative cycle
    for node in nodes:
        if dist[node][node] < 0:
            print("Negative cycle detected!")
            return None, None

    return dist, next_node

def get_fw_path(next_node, u, v):
    if next_node[u][v] is None:
        return []

    path = [u]
    while u != v:
        u = next_node[u][v]
        path.append(u)

    return path

# Reuse edges from B3
def build_weighted_graph():
    graph = defaultdict(list)
    
    edges = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("C", "B", 1),
        ("B", "D", 5),
        ("C", "D", 8)
    ]
    
    for u, v, w in edges:
        graph[u].append((v, w))
    
    return graph, edges

graph, edges = build_weighted_graph()

nodes = set()
for u, v, w in edges:
    nodes.add(u)
    nodes.add(v)

dist, next_node = floyd_warshall(nodes, edges)

# Print distance matrix
print("Distance Matrix:")
for i in nodes:
    for j in nodes:
        print(f"{i}->{j}: {dist[i][j]}", end=" | ")
    print()

# Example path reconstruction
print("\nExample Path A -> D:")
path = get_fw_path(next_node, "A", "D")
print("Path:", path)