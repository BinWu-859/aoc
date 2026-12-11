import sys

directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
d_name = ['D', 'R', 'L', 'U']
def calc_shortest_path(board, robots):
    ret = 0
    for rbt in robots:
        score=[]
        shelf = None
        for i in range(len(board)):
            score.append([0]*len(board[i]))
        stack = [rbt]
        while stack:
            r, c = stack.pop()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                #print(nr, nc, r, c)
                if board[nr][nc] == 'S':
                    shelf = (nr, nc)
                    if score[r][c] + 1 < score[nr][nc] or score[nr][nc] == 0:
                        score[nr][nc] = score[r][c] + 1
                elif board[nr][nc] == '.':
                    if score[r][c] + 1 < score[nr][nc] or score[nr][nc] == 0:
                        score[nr][nc] = score[r][c] + 1
                        stack.append((nr, nc))
        #print(score[shelf[0]][shelf[1]])
        ret += score[shelf[0]][shelf[1]]
    return ret
def calc_shortest_path_sync(board, robots, limit):
    # It will really take a long time to finish the search
    l = limit
    while True:
         found, val = calc_shortest_path_sync_with_limit(board, robots, l)
         if found:
             return val
         l *= 2

def calc_shortest_path_sync_with_limit(board, robots, limit):
    ret = 0
    nrbts = len(robots)
    shelf = [(0, 0)]* nrbts
    cc = 0
    #stack = [([(rbt[0], rbt[1]) for rbt in robots], '')]
    stack = [([(rbt[0], rbt[1]) for rbt in robots], 0)]


    key = ','.join(f'{r},{c}' for r, c in stack[0][0])
    score={key: 0}
    min_shelf_score = limit
    solution_found = False
    while stack:
        bs = stack.pop()
        #cur_score = len(bs[1])
        cur_score = bs[1]
        for di, (dr, dc) in enumerate(directions):
            all_S = True
            can_move = False
            s = []
            for i, rbt in enumerate(bs[0]):
                r, c = rbt
                nr, nc = r + dr, c + dc
                if board[nr][nc] != '#':
                    can_move = True
                else:
                    nr, nc = r, c
                if board[nr][nc] == 'S':
                    shelf[i] = (nr, nc)
                else:
                    all_S = False
                s.append((nr, nc))
            new_key = ','.join(f'{nr},{nc}' for nr, nc in s)
            if all_S:
                if new_key not in score or cur_score + 1 <= score[new_key]:
                    score[new_key] = cur_score + 1
                    min_shelf_score = score[new_key]
                    solution_found = True
                #print('All shelves reached:', new_key, score[new_key], bs[1]+d_name[di])

            elif can_move:
                if min_shelf_score != 0 and cur_score + 1 >= min_shelf_score:
                    continue
                if new_key not in score or cur_score + 1 < score[new_key]:
                    score[new_key] = cur_score + 1
                    #print(old_key, score[old_key])
                    #print(new_key, score[new_key])
                    #stack.append((s, bs[1]+d_name[di]))
                    stack.append((s, cur_score + 1))
                    #print(bs, '->', s, new_key, score[new_key], d_name[di])
        cc += 1
    key = ','.join(f'{r},{c}' for r, c in shelf)
    #print('Shelf key:', key, score[key])

    return solution_found, min_shelf_score

board = []
robots = []
ans1 = 1
ans2 = 1
for line in sys.stdin:
    l = line.strip()
    #print('->', l)
    all_s = [i for i, ch in enumerate(l) if ch == '@']
    s_r = len(board)
    if all_s:
        for s_c in all_s:
            robots.append((s_r, s_c))
    board.append(list(l))
    if len(l) == 0:
        #print('w', board, robots)
        ret = calc_shortest_path(board, robots)
        ans1 *= ret
        ans2 *= calc_shortest_path_sync(board, robots, ret)
        board = []
        robots = []
#print('ow', board, robots)
ret = calc_shortest_path(board, robots)
ans1 *= ret
ans2 *= calc_shortest_path_sync(board, robots, ret)
print(ans1)
print(ans2)






