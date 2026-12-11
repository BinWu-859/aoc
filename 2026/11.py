import sys

from numpy import insert


instructions = []
for line in sys.stdin:
    # (sign of acc, adjust number),(lt(1) or gt(2)  number)
    ins = []
    l = line.strip().split()

    if l[2][0] == 'a':
        ins.append((1, int(l[4])))
    elif l[3][0] == '-':
        ins.append((-1, int(l[2])))
    if len(l) > 5:
        if l[7] == '<':
            ins.append((1, int(l[8])))
        elif l[7] == '>':
            ins.append((2, int(l[8])))
        else:
            ins.append((0, 0))
    instructions.append(ins)
    print(ins)

def run_instruction(ans, ins):
    for i in ins:
        if len(i) == 2:
            if i[1][0] == 1 and ans >= i[1][1]:
                continue
            if i[1][0] == 2 and ans <= i[1][1]:
                continue
        #print('CALC: ', i, ans, '=', i[0][0] * ans + i[0][1])
        ans = i[0][0] * ans + i[0][1]
    return ans


print(run_instruction(2026, instructions))

def roots_merge(rs, new_root):
    ret=[]
    cur = new_root
    #print("Before:", rs, new_root)
    insert_idx = 0
    remove_count= 0
    for i, (s, e) in enumerate(rs):
        if cur is None:
            break
        if cur[1] < s - 1:
            break
        if cur[0] > e + 1:
            insert_idx = i+1
            continue
        
        ns = min(cur[0], s)
        ne = max(e, cur[1])
        cur = (ns, ne)
        remove_count += 1
    #print("insert_idx:", insert_idx, "remove_count:", remove_count)
 
    rs.insert(insert_idx, cur)
    del rs[insert_idx+1:insert_idx+1+remove_count]
    #print("After:", rs)
    return rs
   

roots = list([(2026, 2026)])
for i, ins in enumerate(instructions[::-1]):
    new_roots = []
    print(i, '/' , len(instructions), len(roots))
    for s, e in roots:
        if ins[0][0] == 1:
            origin_s = s - ins[0][1]
            origin_e = e - ins[0][1]
        else:
            origin_s = ins[0][1] - e
            origin_e = ins[0][1] - s
        if len(ins) == 2:
            if ins[1][0] == 1:
                if origin_s < ins[1][1]:
                    ns = origin_s
                    ne = min(origin_e, ins[1][1] - 1)
                    new_roots= roots_merge(new_roots, (ns, ne))
                if e >= ins[1][1]:
                    ns = max(s, ins[1][1])
                    ne = e
                    new_roots= roots_merge(new_roots, (ns, ne))
                continue
            if ins[1][0] == 2:
                if origin_e > ins[1][1]:
                    ns = max(origin_s, ins[1][1] + 1)
                    ne = origin_e
                    new_roots= roots_merge(new_roots, (ns, ne))
                if s <= ins[1][1]:
                    ns = s
                    ne = min(e, ins[1][1])
                    new_roots= roots_merge(new_roots, (ns, ne))
                continue
        new_roots= roots_merge(new_roots, (origin_s, origin_e))
    roots = new_roots
    #print(roots)


print(sum([e - s + 1 for s, e in roots]))





