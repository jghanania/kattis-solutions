# Problem: Where's My Internet??
# Link: https://open.kattis.com/contests/m68tjy/problems/wheresmyinternet

from collections import deque
from collections import defaultdict

# Take input
n, m = map(int, input().split())
connections = [tuple(map(int, input().split())) for _ in range(m)]

# Create a graph representation using adjacency list
graph = defaultdict(list)
for a, b in connections:
    graph[a].append(b)
    graph[b].append(a)

# Set to keep track of visited houses
visited = set()
queue = deque([1])  # Start BFS from house 1
visited.add(1)

# BFS to visit all connected houses
while queue:
    house = queue.popleft()
    for neighbor in graph[house]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

# Find the houses that are not connected
houses_left = set(range(1, n + 1)) - visited

# Output
if houses_left:
    for house in sorted(houses_left):  # Optional: sorted output
        print(house)
else:
    print("Connected")
