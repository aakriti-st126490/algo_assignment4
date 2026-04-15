from collections import defaultdict
import heapq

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

def dijkstra(graph, start):
    pq = [(0, start)]  # (distance, node)
    dist = {start: 0}
    parent = {start: None}
    
    while pq:
        current_dist, u = heapq.heappop(pq)
        
        if current_dist > dist.get(u, float('inf')):
            continue
        
        for v, w in graph[u]:
            new_dist = current_dist + w
            
            if new_dist < dist.get(v, float('inf')):
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(pq, (new_dist, v))
    
    return dist, parent

def bellman_ford(nodes, edges, start):
    dist = {node: float('inf') for node in nodes}
    parent = {node: None for node in nodes}
    
    dist[start] = 0
    
    # Relax edges V-1 times
    for _ in range(len(nodes) - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
    
    # Check negative cycle
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            print("Negative cycle detected!")
            return None, None
    
    return dist, parent

def get_path(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent.get(target)
    return path[::-1]

graph, edges = build_weighted_graph()

# Collect all nodes
nodes = set()
for u, v, w in edges:
    nodes.add(u)
    nodes.add(v)

start = "A"

print("=== DIJKSTRA ===")
d_dist, d_parent = dijkstra(graph, start)

for node in d_dist:
    path = get_path(d_parent, node)
    print(f"{start} -> {node}: Distance = {d_dist[node]}, Path = {path}")


print("\n=== BELLMAN-FORD ===")
b_dist, b_parent = bellman_ford(nodes, edges, start)

if b_dist:
    for node in b_dist:
        path = get_path(b_parent, node)
        print(f"{start} -> {node}: Distance = {b_dist[node]}, Path = {path}")