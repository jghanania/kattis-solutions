# Problem: Arctic Network
# Link: https://open.kattis.com/contests/m68tjy/problems/arcticnetwork

def calculate_distance(p1, p2):
    #Calculate distance between two points (x,y) using pythagoras
    return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)**(1/2)

def find(parent_list, x):
    #Find the parent of a node in a union-find structure
    if parent_list[x] != x: # if x isn't the parent of its set, check the saved parent, traveling up the path until it finds the root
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
    else: # if the tree are of equal heights, one is chosen arbitrarily and rank is increased
        parent[root_y] = root_x
        rank[root_x] += 1

def minimum_d_for_network(cases):
    results = []

    for case in cases:
        S, P, outposts = case
        edges = []

        # Generate all edges with distances
        for i in range(P):
            for j in range(i + 1, P):
                distance = calculate_distance(outposts[i], outposts[j])
                edges.append((distance, i, j))

        # Sort edges by distance
        edges.sort()

        # Kruskal's MST
        parent_list = list(range(P)) # each nodes is its own parent at the start
        rank = [0] * P # all parents are set to rank 0
        mst_edges = []

        for edge in edges:
            distance, outpost_a, outpost_b = edge
            if find(parent_list, outpost_a) != find(parent_list, outpost_b): # the roots are the same, ignore edge, as the nodes are already connected
                union(parent_list, rank, outpost_a, outpost_b) # else merge the two trees
                mst_edges.append(distance) # save the chosen edges into list

        # Minimum D is the P-S-1th largest edge in the MST, as each satellite connection removes the necessity of one radio connection
        mst_edges.sort()
        results.append(f"{mst_edges[P - S - 1]:.2f}") #format float to 2 decimal

    return results


n = int(input())
cases = []

for i in range(n):
    s, p = map(int, input().split())
    outposts = [tuple(map(int, input().split())) for input_line in range(p)] # create list of all outpost position
    cases.append((s, p, outposts))

# Compute results
results = minimum_d_for_network(cases)

for result in results:
    print(result)
