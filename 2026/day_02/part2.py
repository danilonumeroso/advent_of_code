N = 3000

waypoints = list("roygbv")

with open("../inputs/day_02.txt") as f:
    program = f.read()

start = 0
steps = []
i = 0

program = list(program)
priority = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}

program.sort(key=lambda x: priority[x])

for instr in program:
    while not(waypoints[i%len(waypoints)] == instr and i != start):
        i += 1
    
    steps.append(i-start)
    start = i

print(steps)
print(sum(steps))