with open("../inputs/day_03.txt") as f:
    charmap = [x.strip() for x in f.readlines()]


indices_dict = {}
for i, line in enumerate(charmap):
    for j, ch in enumerate(line):
        if ch == "#":
            indices_dict[(i,j)] = 1

indices = list(indices_dict.keys())

squares_found = {}

for i, x in enumerate(indices):
    for y in indices[i+1:]:
        # Let x,y be two (candidate) vertices of a square
        dx, dy = y[0] - x[0], y[1] - x[1]  # get the vector xy
        # rotate the vector xy by 90 degrees - which is r = (xy[1], -xy[0]) - and project from
        # the two candidate vertices. if (x + r) and (y+r) are two '#' then it's a square.
        if (x[0] + dy, x[1] - dx) in indices_dict and (y[0] + dy, y[1] - dx) in indices_dict:
            vertices = sorted([x, y, (x[0] + dy, x[1] - dx), (y[0] + dy, y[1] - dx)])
            squares_found[tuple(vertices)] = 1
        

print(len(squares_found.keys()))
