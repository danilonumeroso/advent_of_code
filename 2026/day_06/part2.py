import math
from collections import deque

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

manual = dict()

with open("../inputs/day_06.txt") as f:
    for line in f.readlines():
        key, adj = line.strip().split('-')
        key, adj = int(key), [int(x) for x in adj.split(',')]

        if key not in manual:
            manual[key] = []

        for x in adj:
            manual[key].append(x)
            if x not in manual:
                manual[x] = []
            manual[x].append(key)

GRID_SIZE = 41
corners = [n for n in manual if len(manual[n]) == 2]
dists = {c: bfs(c) for c in corners}

a, b = corners[0], corners[1] # 531, 1285 are adjacent corners.
assert dists[a][b] == GRID_SIZE - 1

local_coordinate_1 = ((dists[a][1] - (dists[a][1]+GRID_SIZE-1-dists[b][1])/2), (dists[a][1]+GRID_SIZE-1-dists[b][1])/2)
local_coordinate_2 = ((dists[a][2] - (dists[a][2]+GRID_SIZE-1-dists[b][2])/2), (dists[a][2]+GRID_SIZE-1-dists[b][2])/2)
local_coordinate_3 = ((dists[a][3] - (dists[a][3]+GRID_SIZE-1-dists[b][3])/2), (dists[a][3]+GRID_SIZE-1-dists[b][3])/2)

"""The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35."""

goal_1 = (47, 30)
goal_2 = (29, 59)
goal_3 = (56, 35)

transforms = [
    lambda r, c: ( r,  c), lambda r, c: ( c,  r),
    lambda r, c: (-r,  c), lambda r, c: (-c,  r),
    lambda r, c: ( r, -c), lambda r, c: ( c, -r),
    lambda r, c: (-r, -c), lambda r, c: (-c, -r),
]

right_transform = None
right_delta = None
for i, T in enumerate(transforms):
    coords_1, coords_2, coords_3 = T(*local_coordinate_1), T(*local_coordinate_2), T(*local_coordinate_3)

    delta = goal_1[0] - coords_1[0], goal_1[1] - coords_1[1]

    if coords_2[0] + delta[0] == goal_2[0] and coords_2[1] + delta[1] == goal_2[1] and \
    coords_3[0] + delta[0] == goal_3[0] and coords_3[1] + delta[1] == goal_3[1]:
        right_transform = i
        right_delta = delta
        break


print(right_transform)
coords_2026 = transforms[right_transform](*((dists[a][2026] - (dists[a][2026]+GRID_SIZE-1-dists[b][2026])/2), (dists[a][2026]+GRID_SIZE-1-dists[b][2026])/2))

print(f"2026 coords: {(coords_2026[0]+right_delta[0], coords_2026[1] + right_delta[1])}")