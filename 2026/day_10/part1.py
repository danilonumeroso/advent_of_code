from collections import deque

with open("../inputs/day_10.txt") as f:
    blocks = f.read().strip().split("\n\n")

regions = []
for block in blocks:
    grid = [list(line) for line in block.splitlines()]
    robots = [(i, j) for i, row in enumerate(grid) for j, c in enumerate(row) if c == '@']
    shelters = [(i, j) for i, row in enumerate(grid) for j, c in enumerate(row) if c == 'S']
    regions.append((grid, robots, shelters))

UP, DOWN, RIGHT, LEFT = (-1, 0), (+1, 0), (0, +1), (0, -1)

INF = float('inf')


def bfs(grid, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        i, j = queue.popleft()
        for di, dj in (UP, DOWN, RIGHT, LEFT):
            ni, nj = i + di, j + dj
            # regions are walled in by '#', so no bound check is needed
            if grid[ni][nj] != '#' and (ni, nj) not in dist:
                dist[(ni, nj)] = dist[(i, j)] + 1
                queue.append((ni, nj))
    return dist


def cost_matrix(grid, robots, shelters):
    """costs[i][j] = fewest moves from robot i to shelter j (INF if unreachable)."""
    costs = []
    for robot in robots:
        dist = bfs(grid, robot)
        costs.append([dist.get(shelter, INF) for shelter in shelters])
    return costs


product = 1
for grid, robots, shelters in regions:
    costs = cost_matrix(grid, robots, shelters)
    product *= sum(costs[i][i] for i in range(len(robots)))

print(product)


