# Problem: Freckles
# Link: https://open.kattis.com/contests/m68tjy/problems/freckles

import heapq
import math

# Function to calculate the squre of distance between two points p1 and p2 (square root later to avoid computing unused distances)
def calculate_distance(p1, p2):
    return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2

# Find the parent of a node in a union-find structure
def find(parent_list, x):
    # if x isn't the parent of its set, check the saved parent, traveling up the path until it finds the root
    if parent_list[x] != x:
        parent_list[x] = find(parent_list, parent_list[x])
    return parent_list[x]

# Union function to merge two sets (x and y) based on rank (size optimization)
def union(parent, rank, x, y):
    root_x = find(parent, x)  # Find the root of x
    root_y = find(parent, y)  # Find the root of y
    
    if root_x != root_y: # If x and y are not already connected
        # Union by rank (attach the smaller tree to the larger one)
        if rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        elif rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        else:
            parent[root_y] = root_x
            rank[root_x] += 1


def minimum_d_for_network(cases):
    results = [] 
    for n, dots in cases:
        edges = [(calculate_distance(dots[i], dots[j]), i, j) for i in range(n) for j in range(i + 1, n)]
        # Heapify the edges (min-heap, sorted by distance)
        heapq.heapify(edges)

        # Union-Find structure initialization
        parent_list = list(range(n)) # Each point initially points to itself
        rank = [0] * n # Rank array to optimize union operations
        mst_edges = [] # To store the edges that are part of the MST

         # While there are still edges and we haven't yet found n-1 edges for the MST
        while edges and len(mst_edges) < n - 1:
            # Pop the edge with the smallest distance
            distance, dot_a, dot_b = heapq.heappop(edges)
            # If dot_a and dot_b are not connected (belong to different sets), unite them
            if find(parent_list, dot_a) != find(parent_list, dot_b):
                union(parent_list, rank, dot_a, dot_b) # Union the two sets
                mst_edges.append(distance) # Add the edge's distance to the MST

        # Add the sum of all the distances of our mst to result list
        results.append(f"{sum(math.sqrt(d) for d in mst_edges):.2f}")

    return results


# Read and process input
cases = []
case_n = int(input())
input()

for i in range(case_n):
    n = int(input())
    freckels = [tuple(map(float, input().split())) for _ in range(n)]
    if i != case_n - 1:
        input()
    cases.append((n, freckels))

# Get result list and print it
results = minimum_d_for_network(cases)

for result in results:
    print(result)
