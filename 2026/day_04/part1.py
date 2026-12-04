import tqdm

def is_solution(goal, candidate):
    if len(candidate) == 0:
        return False
    
    for i in range(len(goal)):
        if goal[i] == "?":
            continue
        if goal[i] != candidate[i%len(candidate)]:
            return False

    return True

def backtrack(goal, candidate, max_len):
    if len(candidate) > max_len:
        return None

    if is_solution(goal, candidate):
        return len(candidate)
    
    for choice in ['r', 'o', 'y', 'g', 'b', 'v']:
        candidate += choice
        if (result := backtrack(goal, candidate, max_len)) is not None:
            return result
        candidate = candidate[:-1]

    return None

with open("../inputs/day_04.txt") as f:
    barcodes = [x.strip() for x in f.readlines()]

solutions = []

for barcode in tqdm.tqdm(barcodes):
    for max_len in range(1, len(barcode)+1):
        if (result := backtrack(barcode, "", max_len)) is not None:
            solutions.append(result)
            break

print(sum(solutions))