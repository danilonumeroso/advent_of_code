import sys

sys.setrecursionlimit(100_000)

with open("../inputs/day_09.txt") as f:
    grid = [list(line.strip()) for line in f.readlines()]

ROWS, COLS = len(grid), len(grid[0])

UP, DOWN, RIGHT, LEFT = (-1, 0), (+1, 0), (0, +1), (0, -1)

CONNECTS = {
    '|': {UP, DOWN},
    '-': {LEFT, RIGHT},
    'F': {RIGHT, DOWN},
    '7': {DOWN, LEFT},
    'L': {UP, RIGHT},
    'J': {UP, LEFT},
}

COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def is_obstruction(i, j):
    is_out_of_bound = i < 0 or i >= ROWS or j < 0 or j >= COLS
    return is_out_of_bound or grid[i][j] == '#'


def move(pos, d):
    return pos[0] + d[0], pos[1] + d[1]


def is_certain(candidates, pos, d):
    """The edge from pos towards d is forced: every candidate on one of its two ends uses it."""
    nxt, back = move(pos, d), (-d[0], -d[1])
    return all(d in CONNECTS[t] for t in candidates[pos]) or \
        (nxt in candidates and all(back in CONNECTS[t] for t in candidates[nxt]))


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def add_certain_edges(candidates, parent, size, pos):
    """Join pos with the neighbours it is certainly connected to."""
    for d in (UP, DOWN, LEFT, RIGHT):
        nxt = move(pos, d)
        if nxt in candidates and is_certain(candidates, pos, d):
            a, b = find(parent, pos), find(parent, nxt)
            if a != b:
                parent[a] = b
                size[b] += size[a]


def chains(candidates):
    """Union-find of the pieces of loop already fixed (forced edges)."""
    parent = {pos: pos for pos in candidates}
    size = {pos: 1 for pos in candidates}
    for pos in candidates:
        add_certain_edges(candidates, parent, size, pos)
    return parent, size


def fits(candidates, parent, size, pos, tile):
    """Can tile go at pos given the candidates of its neighbours?"""
    # rule 1: connections must be mutual
    for d in (UP, DOWN, LEFT, RIGHT):
        nxt = move(pos, d)
        connects = d in CONNECTS[tile]

        if is_obstruction(*nxt):
            if connects:  # can't point to an obstruction or outside the grid
                return False
            continue

        back = (-d[0], -d[1])
        some_point_to_me = any(back in CONNECTS[t] for t in candidates[nxt])
        all_point_to_me = all(back in CONNECTS[t] for t in candidates[nxt])

        if connects and not some_point_to_me:   # nobody there can connect back
            return False
        if not connects and all_point_to_me:    # whatever it is, it points to me
            return False

    # rule 3: no loop can close unless it goes through every tile
    joined = {find(parent, pos)}
    for d in CONNECTS[tile]:
        if is_certain(candidates, pos, d):  # edge already part of a chain
            continue
        root = find(parent, move(pos, d))
        if root in joined:
            loop_size = sum(size[r] for r in joined)
            if loop_size != len(candidates):
                return False
        joined.add(root)

    return True


def propagate(candidates):
    """Remove shapes that can't fit until nothing changes. False on contradiction."""
    # candidates only shrink, so forced edges only get added: the union-find
    # can be updated in place instead of being rebuilt after every change.
    parent, size = chains(candidates)
    has_changed = True
    while has_changed:
        has_changed = False
        for pos, tiles in candidates.items():
            if len(tiles) == 1:
                continue
            still_fitting = {t for t in tiles if fits(candidates, parent, size, pos, t)}
            if not still_fitting:
                return False
            if still_fitting != tiles:
                candidates[pos] = still_fitting
                has_changed = True
                add_certain_edges(candidates, parent, size, pos)

    return True


def is_single_loop(candidates):
    parent, _ = chains(candidates)
    return len({find(parent, pos) for pos in candidates}) == 1


def solve(candidates):
    """Backtracking: propagate, then guess on the tile with the fewest candidates."""
    if not propagate(candidates):
        return None

    unresolved = [pos for pos, tiles in candidates.items() if len(tiles) > 1]
    if not unresolved:
        return candidates if is_single_loop(candidates) else None

    pos = min(unresolved, key=lambda p: len(candidates[p]))
    for tile in candidates[pos]:
        guess = {p: set(tiles) for p, tiles in candidates.items()}
        guess[pos] = {tile}
        if (result := solve(guess)) is not None:
            return result

    return None


# candidate shapes for every non-obstruction tile: all 6 for '.', just itself if known.
candidates = {
    (i, j): set(CONNECTS) if grid[i][j] == '.' else {grid[i][j]}
    for i in range(ROWS)
    for j in range(COLS)
    if grid[i][j] != '#'
}

solution = solve(candidates)
assert solution is not None, "no single loop found"

total = 0
for (i, j), tiles in solution.items():
    tile = next(iter(tiles))
    total += COST[tile] * (1 + i + 1000 * j)

print(total)
