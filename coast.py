# Problem: Coast Length
# Link: https://open.kattis.com/contests/oxdzcd/problems/coast

from collections import deque

# list of direction for easy reuse and for loops
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def calculate_coast_length(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Expand the grid by adding a border of water 0 (easier to parse)
    expanded_grid = [[0] * (cols + 2)]
    for row in grid:
        expanded_grid.append([0] + row + [0])
    expanded_grid.append([0] * (cols + 2))

    rows += 2
    cols += 2

    # using bfs to visit all fields
    def mark_sea():
        queue = deque() # create a queue of all fields to visits
        # Start from all outer boundary cells and check all neighboring fields for water
        # Add all outer boundary cells to the queue
        for i in range(rows):
            queue.append((i, 0))  # Left boundary
            queue.append((i, cols - 1))  # Right boundary

        for j in range(cols):
            queue.append((0, j))  # Top boundary
            queue.append((rows - 1, j))  # Bottom boundary

        while queue: # go through queue until it's empty
            x, y = queue.popleft()
            if expanded_grid[x][y] != 0:  # Skip already processed cells
                continue
            expanded_grid[x][y] = -1  # Mark as sea

            for x_dir, y_dir in directions: # check neighboors for water and add them to queue
                n_x = x + x_dir
                n_y = y + y_dir
                if 0 <= n_x < rows and 0 <= n_y < cols and expanded_grid[n_x][n_y] == 0:
                    queue.append((n_x, n_y))


    mark_sea()

    # Calculate the coast length
    coast_length = 0
    for i in range(1, rows - 1):
        for j in range(1, cols - 1):
            if expanded_grid[i][j] == 1:  # Land
                for x_dir, y_dir in directions:
                    x = i + x_dir
                    y = j + y_dir
                    if expanded_grid[x][y] == -1:  # Adjacent to sea
                        coast_length += 1

    return coast_length


# Take input and print result
rows, cols = map(int, input().split())
grid = [list(map(int, input().strip())) for _ in range(rows)]
print(calculate_coast_length(grid))
