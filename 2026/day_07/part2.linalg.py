import numpy as np

# every instruction is a linear equation on the coordinates of the locations:
#   X is at 123,456       ->  X = 123
#   Y is -2,+8 from X     ->  Y - X = -2
#   Z is between A and B  ->  2Z - A - B = 0
# x and y are independent: same matrix, two right-hand sides.
equations = []  # (coefficients {name: coeff}, rhs_x, rhs_y)

with open("../inputs/day_07.txt") as f:
    for line in f.readlines():
        words = line.split()
        name = words[0]
        if words[2] == "at":
            x, y = map(int, words[3].split(','))
            equations.append(({name: 1}, x, y))
        elif words[2] == "between":
            a, b = words[3], words[5]
            equations.append(({name: 2, a: -1, b: -1}, 0, 0))
        else:
            dx, dy = map(int, words[2].split(','))
            other = words[4]
            equations.append(({name: 1, other: -1}, dx, dy))

names = sorted({n for coeffs, _, _ in equations for n in coeffs})
idx = {name: i for i, name in enumerate(names)}

A = np.zeros((len(equations), len(names)))
rhs = np.zeros((len(equations), 2))
for row, (coeffs, rx, ry) in enumerate(equations):
    for n, coeff in coeffs.items():
        A[row, idx[n]] += coeff
    rhs[row] = rx, ry


solution, *_ = np.linalg.lstsq(A, rhs, rcond=None)

x, y = solution[idx["X"]]
print(f"{round(x)},{round(y)}")
