import sys
import numpy as np

d = {}
for line in sys.stdin:
    v = int(line.strip())
    d[v] = d.get(v, 0) + 1
a = np.array(list(d.items()))
s_idx = a[:, 1].argsort()
print(a[s_idx[-3:]][:, 0].prod(), a[s_idx[:3]][:, 0].prod())





