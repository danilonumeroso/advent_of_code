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

corners = [n for n in manual if len(manual[n]) == 2]
dists = [bfs(c) for c in corners]

center = None
for node in manual:
    distances = [d[node] for d in dists] 
    if all(x == distances[0] for x in distances): # center is equidistant from the corners.
        center = node
        break

print(center)