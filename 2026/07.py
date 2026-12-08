import sys
import z3

instruction = []
val = {}
nodes = set()
for line in sys.stdin:
    v = line.strip().split()
    if v[2][0] == 'a':
        val[v[0]] = tuple(map(int, v[3].split(',')))
        nodes.add(v[0])
        continue
    if v[2][0] == 'b':
        instruction.append(('b', v[0], v[3], v[5]))
        nodes.update([v[0], v[3], v[5]])
        continue
    instruction.append(('f', list(map(int, v[2].split(','))), v[0], v[4]))
    nodes.update([v[0], v[4]])
'''
while True:
    ol = len(instruction)
    for ins in instruction:
        a = ins[1]
        b = ins[2]
        c = ins[3]
        if ins[0] == 'b':
            if b in val and c in val:
                val[a] = ((val[b][0] + val[c][0])//2, (val[b][1] + val[c][1])//2)
                instruction.remove(ins)
                continue
            if a in val and b in val:
                val[c] = (2 * val[a][0] - val[b][0], (2 * val[a][1] - val[b][1]))
                instruction.remove(ins)
                continue
            if a in val and c in val:
                val[b] = (2 * val[a][0] - val[c][0], (2 * val[a][1] - val[c][1]))
                instruction.remove(ins)
                continue
        elif ins[0] == 'f':
            d = ins[1]
            a = ins[2]
            b = ins[3]
            if b in val:
                val[a] = (val[b][0] + d[0], val[b][1] + d[1])
                instruction.remove(ins)
                continue
            if a in val:
                val[b] = (val[a][0] - d[0], val[a][1] - d[1])
                instruction.remove(ins)
                continue
    if len(instruction) == ol:
        break
print(val['SHOVEL'])
'''
# Z3 linear solver is a shortcut indeed
solver = z3.Solver()
sx = {}
sy = {}
for n in nodes:
    x = z3.Real(f'{n}_x')
    y = z3.Real(f'{n}_y')
    sx[n] = x
    sy[n] = y
for v in val:
    solver.add(sx[v] == val[v][0])
    solver.add(sy[v] == val[v][1])
for ins in instruction:
    if ins[0] == 'b':
        a = ins[1]
        b = ins[2]
        c = ins[3]
        solver.add(2*sx[a] == (sx[b] + sx[c]))
        solver.add(2*sy[a] == (sy[b] + sy[c]))
    elif ins[0] == 'f':
        d = ins[1]
        a = ins[2]
        b = ins[3]
        solver.add(sx[a] == sx[b] + d[0])
        solver.add(sy[a] == sy[b] + d[1])

solver.check()
print((solver.model()[sx['SHOVEL']], solver.model()[sy['SHOVEL']]))
print((solver.model()[sx['X']], solver.model()[sy['X']]))








