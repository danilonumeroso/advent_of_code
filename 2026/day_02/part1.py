N = 3000

waypoints = list("roygbv")

with open("../inputs/day_02.txt") as f:
    program = f.read()

start = 0
steps = []
i = 0
for instr in program:
    while not(waypoints[i%len(waypoints)] == instr and i != start):
        i += 1
    
    steps.append(i-start)
    start = i

print(steps)
print(sum(steps))