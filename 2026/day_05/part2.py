def run_op(value, op):
    old_value = value
    try:
        if len(op) == 3: # case [x]
            value = op[1] if value == "0" else (value + op[1])
        elif op[1] == "*": # case [*x]
            value = str(int(value) * int(op[2:-1]))
        elif op[1] == "/": # case [/x]
            value = str(int(value) // int(op[2:-1]))
        elif "->" in op: # case [x -> y]
            a, b = op[1:-1].split('->')
            value = value.replace(a, b)
        elif "oct" in op: # case [oct]
            value = oct(int(value))[2:]
        elif "bksp" in op: # case [bksp]
            value = value[:-1] if len(value) > 1 else "0"
    except:
        print(value)
        print(f"something went wrong.\n op: {op}")

    return value if len(value) <= 4 else old_value

def get_compute_neighbours(buttons):
    def compute_neighbours(value):
        for b in buttons:
            yield run_op(value, b)
    return compute_neighbours

def dfs(start, neighbors):
    visited = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        for nxt in neighbors(node):
            if nxt not in visited:
                visited.add(nxt)
                stack.append(nxt)
    return visited

with open("../examples/day_05.txt") as f:
    buttons = f.read().split(' ')

solutions = dfs("0", get_compute_neighbours(buttons))

print(sum(int(s) for s in solutions))