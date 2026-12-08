import math
from collections import deque, defaultdict


def bfs(start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in manual[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def local_coords(node):
    """(row, col) of node in a frame with corner a at (0, 0) and corner b at (0, GRID_SIZE-1).
    Solves dist_a = r + c and dist_b = r + (GRID_SIZE-1-c)."""
    dist_a, dist_b = dists[a][node], dists[b][node]
    c = (dist_a - dist_b + GRID_SIZE - 1) // 2
    return dist_a - c, c


manual = defaultdict(set)

with open("../inputs/day_06.txt") as f:
    for line in f.readlines():
        key, adj = line.strip().split('-')
        for x in map(int, adj.split(',')):
            manual[int(key)].add(x)
            manual[x].add(int(key))

GRID_SIZE = math.isqrt(len(manual))
corners = [n for n in manual if len(manual[n]) == 2]
dists = {c: bfs(c) for c in corners}

# any corner works as origin, b must be adjacent to it (not the opposite one).
a = corners[0]
b = next(c for c in corners if dists[a][c] == GRID_SIZE - 1)

goals = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

# the 8 rotations/reflections of the grid
transforms = [
    lambda r, c: ( r,  c), lambda r, c: ( c,  r),
    lambda r, c: (-r,  c), lambda r, c: (-c,  r),
    lambda r, c: ( r, -c), lambda r, c: ( c, -r),
    lambda r, c: (-r, -c), lambda r, c: (-c, -r),
]

right_transform, right_delta = None, None
for T in transforms:
    x1, y1 = T(*local_coords(1))
    delta = goals[1][0] - x1, goals[1][1] - y1

    def place(node):
        x, y = T(*local_coords(node))
        return x + delta[0], y + delta[1]

    if all(place(node) == goal for node, goal in goals.items()):
        right_transform, right_delta = T, delta
        break

assert right_transform is not None, "no transform matches lights 1, 2, 3"

x, y = right_transform(*local_coords(2026))
print(f"{x + right_delta[0]},{y + right_delta[1]}")
