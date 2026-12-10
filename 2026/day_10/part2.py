import heapq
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


def step(grid, robot, d):
    ni, nj = robot[0] + d[0], robot[1] + d[1]
    return robot if grid[ni][nj] == '#' else (ni, nj)


def distances_from(grid, start):
    """Single-robot BFS: maze distance from start to every reachable tile."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        pos = queue.popleft()
        for d in (UP, DOWN, RIGHT, LEFT):
            nxt = step(grid, pos, d)
            if nxt not in dist:
                dist[nxt] = dist[pos] + 1
                queue.append(nxt)
    return dist


def astar(grid, start, goal):
    """Fewest broadcast instructions from start to goal (tuples of robot positions).
    Heuristic: the robot farthest from its shelter. One instruction moves each robot
    at most one tile, so it never overestimates."""
    to_shelter = [distances_from(grid, shelter) for shelter in goal]

    def h(state):
        return max(to_shelter[i][pos] for i, pos in enumerate(state))

    dist = {start: 0}
    queue = [(h(start), start)]
    while queue:
        _, state = heapq.heappop(queue)
        if state == goal:
            return dist[state]
        for d in (UP, DOWN, RIGHT, LEFT):
            nxt = tuple(step(grid, robot, d) for robot in state)
            if nxt not in dist or dist[state] + 1 < dist[nxt]:
                dist[nxt] = dist[state] + 1
                heapq.heappush(queue, (dist[nxt] + h(nxt), nxt))
    return None


product = 1
for grid, robots, shelters in regions:
    # robot i can only reach shelter i (see part 1)
    product *= astar(grid, tuple(robots), tuple(shelters))

print(product)
