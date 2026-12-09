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


def fits(i, j, tile):
    """Can tile go at (i, j) given its neighbours?"""
    for d in (UP, DOWN, LEFT, RIGHT):
        ni, nj = i + d[0], j + d[1]
        connects = d in CONNECTS[tile]

        if is_obstruction(ni, nj):
            if connects:  # can't point to an obstruction or outside the grid
                return False
            continue

        neighbour = grid[ni][nj]
        if neighbour == '.':  # unknown neighbour: no constraint (yet)
            continue

        # a known neighbour pointing to me forces me to point back, and vice versa
        points_to_me = (-d[0], -d[1]) in CONNECTS[neighbour]
        if connects != points_to_me:
            return False

    return True


def assign():
    has_changed = False
    for i in range(ROWS):
        for j in range(COLS):
            if grid[i][j] != '.':
                continue
            candidates = [tile for tile in CONNECTS if fits(i, j, tile)]
            if len(candidates) == 1:
                grid[i][j] = candidates[0]
                has_changed = True

    return has_changed


while assign():
    pass

total = 0
for i, row in enumerate(grid):
    for j, tile in enumerate(row):
        if tile in COST:
            total += COST[tile] * (1 + i + 1000 * j)

print(total)
