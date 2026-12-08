import sys
import math

def cal_pass(seed, ps, pl):
    #print('cal_pass', 'seed', seed, 'ps', ps, 'pl', pl)
    password = seed
    curr_idx = 1
    password += password[0]
    while True:
        password += password[2 * curr_idx: curr_idx - 1:-1]
        curr_idx +=1
        if len(password) > ps+pl:
            break
    return password[ps : ps + pl]

l = sys.stdin.readline()
seed = l.strip().split()[1]
l = sys.stdin.readline()
ps = int(l.strip().split()[2])
l = sys.stdin.readline()
pl = int(l.strip().split()[2])

print(cal_pass(seed, ps - 1, pl))

'''
 password over seed_len + x(x+1)/2 is reverse of x~2x
 e.g.
 Seed: abcde
 Password start: 100000000000060
 Password length: 8
* password password[100000000000059:100000000000067]
* for x = 14142135 -> start at 99999998250180
* password should on password[2*14142135-1749879:2*14142135:-1]

'''
def find_previous(seed, start, l):
    res = []
    split = False
    # solve the largest integer x satisfying seed_len + x(x+1)/2 <= start
    si = int(math.floor((((start  - len(seed))*8 + 1)**0.5 - 1)/2))
    se = start + l
    fence = (si+1)*(si+2)//2 + len(seed)
    if fence <= se:
        split = True
        se = fence
    start_offset = fence - se
    start_len = se - start
    res.append((si, start_offset, start_len))
    if split:
        #print('next', se, l - start_len)
        res.append(*find_previous(seed, se, l - start_len))
    return res
res=[]
res.append(find_previous(seed, ps - 1 +100000000000000, pl))
res.append([])
for r in res[0]:
    res[1].append(*find_previous(seed, r[0] + r[1], r[2]))
# 2nd break down is well enough, and no need to reverse the order
# Fortunately, my input does not require any split
for r in res[1]:
    print(cal_pass(seed, r[0] + r[1], r[2]))





