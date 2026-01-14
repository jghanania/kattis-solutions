# Problem: Minimum Spanning Tree
# Link: https://open.kattis.com/contests/m68tjy/problems/minspantree

def find(parent_list, x):
    # Find the parent of a node in a union-find structure

    # if x isn't the parent of its set, check the saved parent, traveling up the path until it finds the root
    if parent_list[x] != x:
        parent_list[x] = find(parent_list, parent_list[x])
    return parent_list[x]


def union(parent, rank, x, y):
    root_x = find(parent, x)
    root_y = find(parent, y)
    # check which tree is bigger and attach the smaller tree to it. This keeps find() faster
    if rank[root_x] > rank[root_y]:
        parent[root_y] = root_x
    elif rank[root_x] < rank[root_y]:
        parent[root_x] = root_y
    else:  # if the tree are of equal heights, one is chosen arbitrarily and rank is increased
        parent[root_y] = root_x
        rank[root_x] += 1


def minimum_spanning_tree(cases):
    results = []

    for case in cases:
        n, m, edges = case

        # Sort edges by distance
        edges.sort(key=lambda x: x[2])

        # Kruskal's MST
        parent_list = list(range(n))  # each nodes is its own parent at the start
        rank = [0] * n  # all parents are set to rank 0
        
        mst_edges = [] # list of weights of the connections
        connections = [] # list of node pairs that are connected
        connected_nodes = set() # list of nodes that are connected to the tree

        for edge in edges:
            u, v, weight = edge

            # the roots are the same, ignore edge, as the nodes are already connected
            if find(parent_list, u) != find(parent_list, v):
                union(parent_list, rank, u, v)  # else merge the two trees

                # save the chosen edges into lists
                mst_edges.append(weight)
                connections.append(sorted([u, v]))
                connected_nodes.add(u)
                connected_nodes.add(v)

        connections.sort()

        # Check if all node are connected
        for i in range(n):
            if i not in connected_nodes:
                mst_edges = False

        # If edges were found save the total weight and node connections in result
        if mst_edges:
            results.append(sum(mst_edges))  # format float to 2 decimal
            for u, v in connections:
                results.append(f"{u} {v}")
        else:
            results.append("Impossible")

    return results


cases = []

while True:
    n, m = map(int, input().split())

    if n == 0 and m == 0:
        break

    edges = ([tuple(map(int, input().split())) for input_line in range(m)])  # create list of all edges
    cases.append((n, m, edges))

# Compute results
results = minimum_spanning_tree(cases)

for result in results:
    print(result)
