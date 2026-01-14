# Problem: Torn To Pieces
# Link: https://open.kattis.com/contests/m68tjy/problems/torn2pieces

from collections import defaultdict

# Input
n = int(input())

connections = [tuple(input().split()) for _ in range(n)]

# Create a graph representation using adjacency list
graph = defaultdict(list)
for connection in connections:
    for i in range(1, len(connection)):
        # Avoid duplicate connections
        if connection[i] not in graph[connection[0]]:
            graph[connection[0]].append(connection[i])
        if connection[0] not in graph[connection[i]]:
            graph[connection[i]].append(connection[0])

# Input start and end nodes
start, end = input().split()


# DFS function to find the shortest path
def dfs(node, end, visited, path, shortest):
    visited.add(node)  # Mark the node as visited
    path.append(node)  # Add the current node to the path

    # If we reach the end node, check if it's the shortest path
    if node == end:
        if not shortest or len(path) < len(shortest):
            shortest.clear()
            shortest.extend(path)
    else:
        # Continue DFS for all neighbors
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor, end, visited, path, shortest)

    # Backtrack
    visited.remove(node)
    path.pop()


# Initialize variables for DFS
visited = set()
path = []
shortest = []

# Perform DFS
dfs(start, end, visited, path, shortest)

# Output the result
if shortest:
    print(" ".join(shortest))
else:
    print(f"no route found")
