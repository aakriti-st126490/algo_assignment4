from collections import deque, defaultdict

# Step 1: Build graph (ignoring weights)
def build_graph():
    graph = defaultdict(list)
    
    edges = [
        ("A", "B"),
        ("A", "C"),
        ("C", "B"),
        ("B", "D"),
        ("C", "D")
    ]
    
    for u, v in edges:
        graph[u].append(v)
    
    return graph

# Step 2: BFS
def bfs(graph, start):
    queue = deque([start])
    visited = set([start])
    
    distance = {start: 0}
    parent = {start: None}
    
    while queue:
        node = queue.popleft()
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
                distance[neighbor] = distance[node] + 1
                parent[neighbor] = node
    
    return distance, parent

# Step 3: Path reconstruction
def get_path(parent, target):
    path = []
    
    while target is not None:
        path.append(target)
        target = parent.get(target)
    
    path.reverse()
    return path

# Step 4: Run everything
graph = build_graph()
start_node = "A"

distance, parent = bfs(graph, start_node)

# Step 5: Output
print("BFS Results:\n")

for node in distance:
    path = get_path(parent, node)
    print(f"Target: {node}")
    print(f"  Hops: {distance[node]}")
    print(f"  Path: {' -> '.join(path)}\n")