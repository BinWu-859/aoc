import sys
import heapq

directions = [(0, 1), (0, -1), (-1, 0), (1, 0)]
d_name = ['D', 'R', 'L', 'U']
def calc_shortest_path(board, robots, shelves):
    ret = 0
    score = []
    ret_map = []
    for i in range(len(board)):
        score.append([-1]*len(board[i]))
        ret_map.append([-1]*len(board[i]))
    for i, slf in enumerate(shelves):
        #print('Q0', slf)
        stack = [slf]
        score[slf[0]][slf[1]] = 0
        while stack:
            r, c = stack.pop()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                #print(nr, nc, r, c)
                if board[nr][nc] != '#':
                    if score[r][c] + 1 < score[nr][nc] or score[nr][nc] == -1:
                        score[nr][nc] = score[r][c] + 1
                        stack.append((nr, nc))
        #print('Q1',score[robots[i][0]][robots[i][1]])
        ret += score[robots[i][0]][robots[i][1]]
        stack.append(slf)


    return ret, score

def calc_shortest_path_sync(board, robots, limit, path_map):
    # It will really take a long time to finish the search
    l = limit
    while True:
         found, val = calc_shortest_path_sync_with_limit(board, robots, l, path_map)
         if found:
             return val
         l *= 2

def calc_shortest_path_sync_with_limit(board, robots, limit, path_map):
    ret = 0
    nrbts = len(robots)
    shelf = [(0, 0)]* nrbts
    cc = 0
    #stack = [([(rbt[0], rbt[1]) for rbt in robots], '')]
    stack = [(0, 0, [(rbt[0], rbt[1]) for rbt in robots])]


    key = tuple(stack[0][2])
    score={key: 0}
    min_shelf_score = limit
    solution_found = False
    count = 0
    while stack:
        count += 1
        #print(stack)
        priority, cur_score, bs = heapq.heappop(stack)
        #print('->', priority, cur_score, bs, '\n')
        for (dr, dc) in directions:
            all_S = True
            can_move = False
            s = []
            for i, rbt in enumerate(bs):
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

           # priority = 0

            new_key = tuple(s)
            if all_S:
                if new_key not in score or cur_score + 1 <= score[new_key]:
                    score[new_key] = cur_score + 1
                    min_shelf_score = score[new_key]
                print('All shelves reached:', new_key, score[new_key])
                #print('Total iterations:', count)
                return True, min_shelf_score
            #print(stack)

            elif can_move:
                if min_shelf_score != 0 and cur_score + 1 >= min_shelf_score:
                    continue
                if new_key not in score or cur_score + 1 < score[new_key]:
                    score[new_key] = cur_score + 1
                    #print(old_key, score[old_key])
                    #print(new_key, score[new_key])
                    p = [path_map[rr][cc] for rr, cc in s]
                    priority = max(p) + cur_score
                    #print('p:', p, priority, tuple(s))
                    heapq.heappush(stack, (priority, cur_score + 1, tuple(s)))
                    #stack.append((priority, cur_score + 1, tuple(s)))
                    #print(bs, '->', s, new_key, score[new_key], d_name[di])
        if count > 20:
            pass

    key = tuple(shelf)
    print('Shelf key:', key, score[key])
    #print('Total iterations:', count)

    return min_shelf_score

board = []
robots = []
shelves = []
ans1 = 1
ans2 = 1
for line in sys.stdin:
    l = line.strip()
    #print('->', l)
    all_s = [i for i, ch in enumerate(l) if ch == '@']
    all_e = [i for i, ch in enumerate(l) if ch == 'S']
    s_r = len(board)
    robots.extend((s_r, s_c) for s_c in all_s)
    shelves.extend((s_r, s_c) for s_c in all_e)
    board.append(list(l))
    if len(l) == 0:
        #print('w', board, robots)
        ret, path_map = calc_shortest_path(board, robots, shelves)
        ans1 *= ret
        ans2 *= calc_shortest_path_sync(board, robots, ret, path_map)
        board = []
        robots = []
        shelves = []
#print('ow', board, robots)
ret, path_map = calc_shortest_path(board, robots, shelves)
ans1 *= ret
ans2 *= calc_shortest_path_sync(board, robots, ret, path_map)
print(ans1)
print(ans2)






