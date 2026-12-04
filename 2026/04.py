import sys

def count_color(s):
    d = {}
    for c in s:
        if c != '?':
            d[c] = d.get(c, 0) + 1
    return len(d.keys())

def calc_ins(s):
    for ins in range(1, len(s)):
        groups = [s[i::ins] for i in range(ins)]
        found = True
        for j in groups:
            if count_color(j) > 1:
                found = False
                break
        if found:
            return ins
    return len(s)

ans1 = 0
c2 = ''
for line in sys.stdin:
    c = line.strip()
    c2 = c2 + c
    ans1 += calc_ins(c)

print(ans1)
print(calc_ins(c2))







