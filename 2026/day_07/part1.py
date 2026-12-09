import sys
sys.setrecursionlimit(100_000)

cache = {}
instructions = {}

with open("../inputs/day_07.txt") as f:
    for line in f.readlines():
        words = line.split()
        name = words[0]
        if words[2] == "at":                 # X is at 123,456
            x, y = map(int, words[3].split(','))
            instructions[name] = ("at", x, y)
        elif words[2] == "between":          # Z is between X and Y
            instructions[name] = ("between", words[3], words[5])
        else:                                # Y is -2,+8 from X
            dx, dy = map(int, words[2].split(','))
            instructions[name] = ("from", dx, dy, words[4])


def dfs(node):
    print(node)
    if node in cache:
        print("returning", cache[node])
        return cache[node]

    result = None
    rule = instructions[node]
    if rule[0] == "at":
        result = (rule[1], rule[2])
    elif rule[0] == "from":
        other = dfs(rule[3])
        result = (rule[1] + other[0], rule[2] + other[1])
    elif rule[0] == "between":
        p, q = dfs(rule[1]), dfs(rule[2])
        result = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    cache[node] = result
    print(node, "returning", cache[node])
    return result

print(dfs("SHOVEL"))