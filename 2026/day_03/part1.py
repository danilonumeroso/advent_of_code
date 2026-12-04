
with open("../inputs/day_03.txt") as f:
    charmap = [x.strip() for x in f.readlines()]

ROWS, COLS = len(charmap), len(charmap[0])

num_squares = 0

for i, line in enumerate(charmap):
    indices = [_ for _, ch in enumerate(charmap[i]) if ch == "#"]

    for z, j in enumerate(indices):
        for k in indices[z+1:]:
            length = k-j
            if i+length < ROWS and charmap[i+length][j] == "#" and charmap[i+length][k] == "#":
                num_squares += 1


print(num_squares)
