import sys

debug = False
board = []
traces =[]
for line in sys.stdin:
    board.append(list(line.strip()))


nrows = len(board)
ncols = len(board[0])

'''
trace [l, t, r, b] in boolean indicate connection level to neighbors
level 0: not connected
level 1: could be connected
level 2: definitely connected

  t
l X r
  b
'''
trace_dir_weight = [8, 4, 2, 1]
trace_build_helper = {
    3:'F', # 0011
    5:'|', # 0101
    6:'L', # 0110
    9:'7', # 1001
    10:'-', # 1010
    12:'J', # 1100
}
trace_map_value_helper = {
    'F' : 3,
    '|' : 5,
    'L' : 6,
    '7' : 9,
    '-' : 10,
    'J' : 12
}
trace_map_helper = {
    'F' : [0, 0, 1, 1],
    '|' : [0, 1, 0, 1],
    'L' : [0, 1, 1, 0],
    '-' : [1, 0, 1, 0],
    '7' : [1, 0, 0, 1],
    'J' : [1, 1, 0, 0]
}

def build_trace(board, row, col):
    l, t, r, b = 0, 0, 0, 0
    if board[row][col] == '#':
        return [l, t, r, b]
    if col > 0 and board[row][col - 1] not in ['#', '7', 'J', '|']:
        l = 1
        if board[row][col - 1] in ['-', 'F', 'L']:
            l = 2
    if col < ncols - 1 and board[row][col + 1] not in ['#', 'F', 'L', '|']:
        r = 1
        if board[row][col + 1] in ['-', '7', 'J']:
            r = 2
    if row > 0 and board[row - 1][col] not in ['#', 'L', 'J', '-']:
        t = 1
        if board[row - 1][col] in ['|', '7', 'F']:
            t = 2
    if row < nrows - 1 and board[row + 1][col] not in ['#', '7', 'F', '-']:
        b = 1
        if board[row + 1][col] in ['|', 'L', 'J']:
            b = 2
    return [l, t, r, b]

for row in range(nrows):
    trace_r = []
    for cow in range(ncols):
        l, t, r, b = 0, 0, 0, 0
        if board[row][cow] == '#':
            trace_r.append([l, t, r, b])
            continue
        trace_r.append(build_trace(board, row, cow))
    traces.append(trace_r)


loop_count_on_board = nrows * ncols - sum(row.count('#') for row in board)
if debug: print(loop_count_on_board)

def map_trace_char(t):
    if t.count(0) == 2:
        nt = 0
        for i, x in enumerate(t):
            if x != 0:
                nt += trace_dir_weight[i]
        return trace_build_helper[nt], False
    if t.count(2) == 2:
        nt = 0
        for i, x in enumerate(t):
            if x == 2:
                nt += trace_dir_weight[i]
        return trace_build_helper[nt], True
    return None, False

def print_board_guess(b, cg, cm):
    # Some visual improvement for trouble shooting
    if not debug:
        return
    m = {
        '|' : '│',
        '-' : '─',
        'F' : '┌',
        '7' : '┐',
        'L' : '└',
        'J' : '┘',
        }
    nb = []
    if len(cg) > 0 and len(cm) > 0:
        for r in b:
            nb.append([x for x in r])
        for i, (rr, cc) in enumerate(cg):
            if cm[i]:
                nb[rr][cc] = '\033[94m' + m.get(cm[i])+ '\033[0m'
            else:
                nb[rr][cc] = '\033[94m' + '.' + '\033[0m'
    else:
        nb = b
    for r in nb:
        nr = [m.get(x, x) for x in r]
        print(''.join(nr))
    print('---')
def print_board(b):
    print_board_guess(b, [], [])

def count_cost(b):
    r_weight = 1
    c_weight = 1000
    cost = {
        '|' : 2,
        '-' : 3,
        'F' : 5,
        '7' : 7,
        'L' : 11,
        'J' : 13
    }
    total_cost = 0
    for r in range(nrows):
        for c in range(ncols):
            total_cost += cost.get(b[r][c], 0) * (1 + r_weight * r + c_weight * c)
    return total_cost

def overwrite_trace(t, value, r, c):
    t[r][c] = [2 * k for k in trace_map_helper[value]]
    if c > 0:
        if trace_map_value_helper[value] & trace_dir_weight[0]:
            t[r][c - 1][2] = 2
        else:
            t[r][c - 1][2] = 0
    if c < ncols - 1:
        if trace_map_value_helper[value] & trace_dir_weight[2]:
            t[r][c + 1][0] = 2
        else:
            t[r][c + 1][0] = 0
    if r > 0:
        if trace_map_value_helper[value] & trace_dir_weight[1]:
            t[r - 1][c][3] = 2
        else:
            t[r - 1][c][3] = 0
    if r < nrows - 1:
        if trace_map_value_helper[value] & trace_dir_weight[3]:
            t[r + 1][c][1] = 2
        else:
            t[r + 1][c][1] = 0

def repair(b):
    resolved = True
    cur_cost = count_cost(b)
    while True:
        for r in range(nrows):
            for c in range(ncols):
                mapped, _ = map_trace_char(traces[r][c])
                if mapped is not None and board[r][c] != mapped:
                    overwrite_trace(traces, mapped, r, c)
                    b[r][c] = mapped
                if mapped is None:
                    resolved = False
        new_cost = count_cost(b)
        if new_cost == cur_cost:
            break
        cur_cost = new_cost
    return resolved

next_trace_delta = [(0, -1), (-1, 0), (0, 1), (1, 0)]
next_trace_mask = [[1, 1, 0, 1], [1, 1, 1, 0], [0, 1, 1, 1], [1, 0, 1, 1]]

def loop_count(trace, r, c):
    count = 0
    mask = [1, 1, 1, 1]
    nr, nc = r, c
    while True:
        last_count = count
        #print('check', nr, nc, trace[nr][nc], mask)
        for i, v in enumerate(trace[nr][nc]):
            if v * mask[i] == 2:
                #print(next_trace_delta[i])
                nr += next_trace_delta[i][0]
                nc += next_trace_delta[i][1]
                count += 1
                if count > 1 and (nr, nc) == (r, c):
                    return count
                mask = next_trace_mask[i]
                break
        if count == last_count:
            return 0

def guess_options(trace):
    ret = []

    for i in range(4):
        if trace[i] == 1:
            guess = trace[:]
            guess[i] = 2
            ret.append(map_trace_char(guess)[0])
    return ret

def find_candidate(b, t, start):
    sr, sc = start
    for r in range(start[0], nrows):
        for c in range(ncols):
            if c + r * (ncols) <= sr * ncols + sc:
                continue
            if b[r][c] == '.' and t[r][c].count(2) == 1 and t[r][c].count(1) == 2:
                return (r,c)
    return None
def find_candidate_group(b, candidate):
    r, c = candidate
    group = [(r, c)]
    stack = [(r, c)]
    while stack:
        r, c = stack.pop()
        for dr, dc in next_trace_delta:
            nr, nc = r + dr, c + dc
            if 0 <= nr < nrows and 0 <= nc < ncols and b[nr][nc] == '.' and (nr, nc) not in group:
                group.append((nr, nc))
                stack.append((nr, nc))
    return group

def guess(board, t, candidate, candidate_guess_value, candidate_group):
    candidate_map = { (rr, cc): None for rr, cc in candidate_group }
    bad_guess = False
    if debug: print("Trying guess:", candidate_guess_value, "at", candidate)
    # a guess will never directly connect to two traces, so it safe to skip counting the loop
    overwrite_trace(t, candidate_guess_value, *candidate)
    updated = True
    while updated:
        updated = False
        for rr, cc in candidate_group:
            if candidate_map[(rr, cc)] is None:
                # Find some traces in the group could be updated based on the current guess
                nv, connected = map_trace_char(t[rr][cc])
                if nv is None:
                    continue
                candidate_map[(rr, cc)] = nv
                overwrite_trace(t, nv, rr, cc)
                #print("Updating candidate_map at", rr, cc, "with", nv, t[rr][cc])
                if connected:
                    l = loop_count(t, rr, cc)
                    if debug: print("Loop count at", rr, cc, "is", l)
                    # Short loop detected, this guess is bad
                    if l > 0 and l != loop_count_on_board:
                        bad_guess = True
                        updated = False
                        break
                updated = True
    if debug: print("Candidate map after updates:", candidate_map)
    if debug: print_board_guess(board, candidate_group, [candidate_map[(rr, cc)] for rr, cc in candidate_group])

    for rr, cc in candidate_group:
        t[rr][cc] = build_trace(board, rr, cc)
    if bad_guess:
        if debug: print("Bad guess")
        return False

    return True

def guess_and_repair(b, t):
    # Find a node with two '1' connectors and one '2' connector to make a guess
    # stack the node position and guess to track back when it is not a right guess
    #
    need_guess = True
    while need_guess:
        need_guess = False
        candidate = (0, 0)
        while candidate := find_candidate(b, t, candidate):
            candidate_group = find_candidate_group(b, candidate)
            if debug: print("Candidate group:", candidate_group)
            guesses = guess_options(t[candidate[0]][candidate[1]])
            if len(guesses) != 2:
                exit("Unexpected number of guesses at {}".format(candidate))
            # only if a bad guess occurs, we can confirm another guess should be correct
            # if both guess are not bad, leave it as is and continue to the next candidate
            # only check traces in group to save CPU
            if not guess(b, t, candidate, guesses[0], candidate_group):
                overwrite_trace(t, guesses[1], *candidate)
                b[candidate[0]][candidate[1]] = guesses[1]
                need_guess = not repair(b)
            elif not guess(b, t, candidate, guesses[1], candidate_group):
                overwrite_trace(t, guesses[0], *candidate)
                b[candidate[0]][candidate[1]] = guesses[0]
                need_guess = not repair(b)


repair(board)
print(count_cost(board))
print_board(board)
guess_and_repair(board, traces)
#debug = True
print_board(board)
print(count_cost(board))








