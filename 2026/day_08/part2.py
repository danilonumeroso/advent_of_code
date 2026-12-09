with open("../inputs/day_08.txt") as f:
    seed = f.readline().split(':')[1].strip()
    pwd_start = int(f.readline().split(':')[1].strip())
    pwd_len = int(f.readline().split(':')[1].strip())


pwd_start += 100000000000000
pwd = seed
n = 0
S = len(seed)

def length(n, S):
    # length of the string after n steps
    return S + n * (n + 1) // 2

def letter(p, seed):
    while p >= S:
        # step n that wrote p: smallest n with length(n) > p (binary search)
        lo, hi = 1, 2 * 10**8
        while lo < hi:
            mid = (lo + hi) // 2
            if length(mid, S) > p:
                hi = mid
            else:
                lo = mid + 1
        n = lo
        # step n copies positions n-1 .. 2n-2 in reverse:
        # the k-th appended letter comes from position 2n-2-k
        k = p - length(n - 1, S)
        p = 2 * n - 2 - k

    return seed[p]

first = pwd_start - 1 
positions = range(first, first + pwd_len)
password = "".join(letter(p, seed) for p in positions)

print(password)