import sys
import numpy as np

r_len = 0
c_len = 0

m = []

for line in sys.stdin:
    row = list(map(lambda x: x=='#', line.strip()))
    m.append(row)
    r_len = len(row)
c_len = len(m)


ans1 = 0
for r in range(r_len - 1):
    for c in range(c_len - 1):
        if not m[r][c]:
            continue
        for nc in range(c + 1, c_len):
            if m[r][nc]:
                nr = r + nc - c
                if nr < r_len and m[nr][c] and m[nr][nc]:
                    ans1 += 1

print(ans1)

ans2 = 0
for r1 in range(r_len - 1):
    for c1 in range(c_len - 1):
        if not m[r1][c1]:
            continue
        # Only find the squares with (r1, c1) in topleft and (r2, c2) in topright
        # so r2 starts with r1 and c2 starts with c1 + 1 to eliminate the case with (r1, c1) in topright and (r2, c2) in button right
        for r2 in range(r1, r_len):
            for c2 in range(c1 + 1, c_len):
                if not m[r2][c2]:
                    continue
                if r2 + c2 - c1 < r_len and m[r2 + c2 - c1][c2 - r2 + r1] \
                    and c1 - r2 + r1 >= 0 and m[r1 + c2 - c1][c1 - r2 + r1]:
                    ans2 += 1
print(ans2)




