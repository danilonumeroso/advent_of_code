with open("../inputs/day_08.txt") as f:
    seed = f.readline().split(':')[1].strip()
    pwd_start = int(f.readline().split(':')[1].strip())
    pwd_len = int(f.readline().split(':')[1].strip())

print(seed, pwd_start, pwd_len)

pwd = seed
n = 0
while len(pwd) < pwd_len+pwd_start:
    pwd += pwd[n:2*n+1][::-1]
    n += 1

print(pwd[pwd_start-1:pwd_start+pwd_len-1])