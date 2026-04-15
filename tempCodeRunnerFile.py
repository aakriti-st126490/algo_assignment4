from collections import defaultdict

time = 0  # global timer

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


def dfs(graph):
    global time
    time = 0
    
    visited = set()
    discovery = {}
    finish = {}
    parent = {}
    edge_types = []
    
    def dfs_visit(u):
        global time
        visited.add(u)
        time += 1
        discovery[u] = time
        
        for v in graph[u]:
            if v not in visited:
                parent[v] = u
                edge_types.append((u, v, "Tree"))
                dfs_visit(v)
            
            elif v not in finish:
                edge_types.append((u, v, "Back"))
            
            elif discovery[u] < discovery[v]:
                edge_types.append((u, v, "Forward"))
            
            else:
                edge_types.append((u, v, "Cross"))
        
        time += 1
        finish[u] = time
    
    for node in list(graph.keys()):
        if node not in visited:
            parent[node] = None
            dfs_visit(node)
    
    return discovery, finish, parent, edge_types


# Run DFS
graph = build_graph()
discovery, finish, parent, edge_types = dfs(graph)

# Output
print("DFS Results:\n")

for node in discovery:
    print(f"Node: {node}")
    print(f"  Discovery Time: {discovery[node]}")
    print(f"  Finish Time: {finish[node]}")
    print(f"  Parent: {parent[node]}")
    print()

print("Edge Classification:")
for u, v, t in edge_types:
    print(f"{u} -> {v}: {t}")