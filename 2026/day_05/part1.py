from itertools import product

with open("../inputs/day_05.txt") as f:
    buttons = f.read().split(' ')

solutions = set()

programs = set(c for k in range(4) for c in product(buttons, repeat=k))

for p in programs:
    value = "0"
    for op in p:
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
            print(f"something went wrong.\n program: {p}, op: {op}")


    if len(value) > 0:
        try:
            solutions.add(int(value))
        except:
            print(f"can't add {value}")



print(sum(solutions))