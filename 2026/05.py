import sys

def func_app(c, i, u):
    r = c * 10 + i
    if r > 9999:
        return c
    return r

def func_mult(c, i, u):
    r = c * i
    if r > 9999:
        return c
    return r

def func_div(c, i, u):
    return c // i

def func_replace(c, i, n):
    return int(str(c).replace(str(i), str(n)))

def func_oct(c, u1, u2):
    r = int(oct(c)[2:])
    if r > 9999:
        return c
    return r

def func_bksp(c, u1, u2):
    return c // 10

op_list = []
for line in sys.stdin:
    c = line.strip().split()
    for op in c:
        if op[1] == 'b':
            op_list.append((func_bksp, 0, 0))
            continue
        elif op[1] == 'o':
            op_list.append((func_oct, 0, 0))
            continue
        elif op[2] == '-':
            op_list.append((func_replace, int(op[1]), int(op[4])))
            continue
        elif op[1] == '*':
            op_list.append((func_mult, int(op[2]), 0))
            continue
        elif op[1] == '/':
            op_list.append((func_div, int(op[2]), 0))
            continue
        else:
            op_list.append((func_app, int(op[1]), 0))
            continue
    check_max_l = 3
    ans1_d = {0:1}
    for iter in range(check_max_l):
        nl = ans1_d.copy()
        for op in op_list:
            for k in ans1_d.keys():
                nv = op[0](k, op[1], op[2])
                nl[nv] = nl.get(nv, 0) + 1
        ans1_d = nl
    print(sum(list(ans1_d.keys())))

    last_ans1_d_key_count = len(ans1_d.keys())
    while True:
        nl = ans1_d.copy()
        for op in op_list:
            for k in ans1_d.keys():
                nv = op[0](k, op[1], op[2])
                nl[nv] = nl.get(nv, 0) + 1
        ans1_d = nl
        current_ans1_d_key_count = len(ans1_d.keys())
        if current_ans1_d_key_count == last_ans1_d_key_count:
            break
        last_ans1_d_key_count = current_ans1_d_key_count
    print(sum(list(ans1_d.keys())))










