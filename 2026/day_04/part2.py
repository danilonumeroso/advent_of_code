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

def backtrack(goal, max_len):
    candidate = ""
    for j in range(max_len):
        for choice in ['r', 'o', 'y', 'g', 'b', 'v']:
            # check goal every max_len-th position
            # the assigment is good iff we either find the letter `choice` or `?`
            if all(g == "?" or g == choice for g in goal[j::max_len]):
                candidate += choice
                break
        else:
            return None

    return max_len

with open("../inputs/day_04.txt") as f:
    barcodes = [x.strip() for x in f.readlines()]

solutions = []

barcode = "".join(barcodes)

for max_len in range(1, len(barcode)+1):
    if (result := backtrack(barcode, max_len)) is not None:
        solutions.append(result)
        break

print(sum(solutions))