from collections import defaultdict
import sys
sys.setrecursionlimit(100_000)

cache = {}
instructions = defaultdict(list)
on_path = set()   # nodes being resolved in the current recursion path

with open("../inputs/day_07.txt") as f:
    for line in f.readlines():
        words = line.split()
        name = words[0]
        if words[2] == "at":                 # X is at 123,456
            x, y = map(int, words[3].split(','))
            instructions[name].append(("at", x, y))
        elif words[2] == "between":          # Z is between X and Y
            a, b = words[3], words[5]
            instructions[name].append(("between", a, b))   # Z = (A + B) / 2
            instructions[a].append(("mirror", name, b))    # A = 2Z - B
            instructions[b].append(("mirror", name, a))    # B = 2Z - A
        else:                                # Y is -2,+8 from X
            dx, dy = map(int, words[2].split(','))
            other = words[4]
            instructions[name].append(("from", dx, dy, other))    # Y = X + d
            instructions[other].append(("from", -dx, -dy, name))  # X = Y - d



def dfs(node):
    if node in cache:
        return cache[node]
    if node in on_path:   # cycle: this path can't resolve the node
        return None

    on_path.add(node)
    result = None

    for rule in instructions[node]:
        if rule[0] == "at":
            result = (rule[1], rule[2])
        elif rule[0] == "from":
            other = dfs(rule[3])
            if other is not None:
                result = (other[0] + rule[1], other[1] + rule[2])
        elif rule[0] == "between":
            p, q = dfs(rule[1]), dfs(rule[2])
            if p is not None and q is not None:
                result = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        elif rule[0] == "mirror":
            z, other = dfs(rule[1]), dfs(rule[2])
            if z is not None and other is not None:
                result = (2 * z[0] - other[0], 2 * z[1] - other[1])

        if result is not None:
            break

    on_path.remove(node)
    if result is not None:
        cache[node] = result
    return result

print(dfs("X"))