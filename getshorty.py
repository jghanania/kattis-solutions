# Problem: Get Shorty
# Link: https://open.kattis.com/contests/rfq9ju/problems/getshorty

import heapq
from collections import defaultdict

while (True):
    # Input the number of nodes (n) and edges (m)
    n, m = map(int, input().split())
    if n == 0 and m == 0:
        break

    # Create an adjacency list to store the graph
    graph = defaultdict(list)

    # Input edges and build the graph
    for i in range(m):
        a, b, w = input().split()
        a = int(a)
        b = int(b)
        w = float(w)
        graph[a].append((b, w))  # Add edge a -> b with weight w
        graph[b].append((a, w))  # Add edge b -> a with weight w (for undirected graph)


    # Dijkstra-like approach using a max-heap (priority queue)
    def find_max_product(start, target):
        # Max-heap to store (-product, node) because heapq is a min-heap by default
        pq = [(-1, start)]  # Start with product 1 (negate to simulate max-heap)
        max_product = {start: 1}  # To store the maximum product to reach each node
        visited = set()  # Keep track of visited nodes

        while pq:
            current_product, node = heapq.heappop(pq)
            current_product = -current_product  # Revert the negation for product value

            if node == target:
                return current_product

            if node in visited:
                continue

            visited.add(node)

            for neighbor, weight in graph[node]:
                new_product = current_product * weight
                if neighbor not in visited and (neighbor not in max_product or new_product > max_product[neighbor]):
                    max_product[neighbor] = new_product
                    heapq.heappush(pq, (-new_product, neighbor))  # Push negated product to maintain max-heap

        return 0  # If no path to target


    # Find the maximum product path from node 0 to node n-1
    max_product = find_max_product(0, n - 1)

    # Output the result formatted to 4 decimal places
    print(f"{max_product:.4f}")
