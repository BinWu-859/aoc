import sys

# Very specific input!
# for each room, the recursive connection pattern retain the same
# The tricky part is to construct the score of each direction correctly

d = {}
# L, R, D, U
direction = [(0, -1), (0, 1), (1, 0), (-1, 0)]
rev_direction = {(0, -1): 1, (0, 1): 0, (1, 0): 3, (-1, 0): 2}
def exit_score(m_map, entrance, exits, sub_m_map, ent_dir):
    l = len(m_map)
    score = []
    for r in range((l ** 2)):
        score.append([-1, -1, -1, -1].copy())
    stack = [(entrance, ent_dir)]
    score[entrance[0] * l + entrance[1]] = [0, 0, 0, 0]
    while stack:
        (x, y), d = stack.pop()

        for i, (dx, dy) in enumerate(direction):
            nx, ny = x + dx, y + dy
            next_room_e = rev_direction[(dx, dy)]
            if not sub_m_map :
                if 0 <= nx < l and 0 <= ny < l and m_map[nx][ny] != '#':
                    if score[nx * l + ny][next_room_e] == -1 or score[nx * l + ny][next_room_e] > score[x * l + y][d] + 1:
                        score[nx * l + ny][next_room_e] = score[x * l + y][d] + 1
                        stack.append(((nx, ny), next_room_e))
            if sub_m_map:
                room = m_map[x][y]
                if 0 <= nx < l and 0 <= ny < l:
                    #print(room, d, sub_m_map[room])
                    dscore = sub_m_map[room][d][i]
                    if dscore > 0 and (score[nx * l + ny][next_room_e] == -1 or score[nx * l + ny][next_room_e] > score[x * l + y][d] + dscore):
                        score[nx * l + ny][next_room_e] = score[x * l + y][d] + dscore
                        #print('next',m_map[nx][ny], d, (x, y), i, 'dscore:', dscore, dx, dy, rev_direction[(dx, dy)])
                        #print(room ,sub_m_map[room], dscore)
                        stack.append(((nx, ny), rev_direction[(dx, dy)]))
    if sub_m_map:
        ret = []
        for i, e in enumerate(exits):
            room = m_map[e[0]][e[1]]
            v_found = False
            comp = []
            for j, v in enumerate(score[e[0] * l + e[1]]):
                dscore = sub_m_map[room][j][i]
                if v > 0 and dscore > 0:
                    comp.append(v + dscore)
                    v_found = True
            if v_found:
                ret.append(min(comp))
            else:
                ret.append(-1)
        return ret
    #for i in range(l):
    #    print(score[i*l:(i+1)*l])
    #print('===', entrance)
    ret = []
    for e in exits:
        if e == entrance:
            ret.append(-1)
            continue
        if max(score[e[0] * l + e[1]]) == -1:
            ret.append(-1)
            continue
        ret.append(min([v + 1 if v > 0 else v for v in score[e[0] * l + e[1]] if v >= 0]))
    return ret
def calc_m_score(m_map, sub_map):
    l = len(m_map)
    left = (l//2 , 0)
    right = (l//2, l - 1)
    up = (0, l//2)
    down = (l - 1, l//2)

    ret = []
    for i, entrance in enumerate([left, right, down, up]):
        ret.append(exit_score(m_map, entrance, [left, right, down, up], sub_map, i))
    return ret

def read_room():
    l = sys.stdin.readline().strip()
    if len(l) == 0:
        return
    name = l[6]
    sys.stdin.readline()
    r_map = []
    l = sys.stdin.readline().strip()
    m_len = len(l)
    r_map.append(list(l))
    for i in range(m_len - 1):
        l = sys.stdin.readline().strip()
        r_map.append(list(l))
    sys.stdin.readline()
    m_map = []
    for i in range(m_len):
        l = sys.stdin.readline().strip()
        m_map.append(list(l))
    d[name] = [calc_m_score(m_map, None), r_map, m_map]



while True:
    read_room()
    if len(sys.stdin.readline()) > 0:
        sys.stdin.readline()
        continue
    break

c_map = {}
for cc in d:
    c_map[cc] = d[cc][0]

for i in range(9):
    n_map = {}
    for cc in d:
        n_map[cc] = calc_m_score(d[cc][1], c_map)
        #print(cc, c_map[cc], n_map[cc])
    c_map = n_map.copy()
print(c_map['T'][0][1] - 1)
'''
manual recursive expansions once
for c in d:
    nd =[]
    size = len(d[c][1])

    for i in range(size**2):
        nl = []
        k = d[c][1][i // size]

        for j in k:
            nl.extend(d[j][2][i % size])
        nd.append(nl)

    c_map[c] = calc_m_score(nd, None)
for c in c_map:
    print(c, c_map[c])
'''









