import sys

network = {}
for line in sys.stdin:
    c = line.strip().split('-')
    node = c[0]
    neighbor = c[1].split(',')
    #print(node, neighbor)
    for n in neighbor:
        if node not in network:
            network[node] = set()
        network[node].add(n)
        if n not in network:
            network[n] = set()
        network[n].add(node)

#print(network, len(network)**0.5)

corners = []
for node, neighbors in network.items():
    if len(neighbors) == 2:
        corners.append(node)
#print(corners)
D = int(len(network)**0.5) - 1
# the center node should be the only node having distance D to the four corners
# D is the distance between the nearby corners, i.e. the side length of the square
attack_ranges = []
for c in corners:
    ar = set()
    ar.add(c)
    for i in range(D):
        new_ar = ar.copy()
        for node in ar:
            #print(c, ar)
            new_ar.update(network[node])
        ar.update(new_ar)
    #print(c, ar)
    attack_ranges.append(ar)
print(list(set.intersection(*attack_ranges))[0])

coordinates = {}
coord_map = [[] for _ in range(D + 1)]
coordinates[corners[0]] = (0, 0)
coord_map[0].append(corners[0])
tl = 0
# Use corner 0 as the topleft corner with coordinates (0, 0) and build the grid accordingly
for i, c in enumerate(corners):
    if c not in attack_ranges[0]:
        #coordinates[c] = (D, D)
        br = i
        break
for i, c in enumerate(corners):
    if i not in (tl, br):
        tr = i
        #coordinates[c] = (0, D)
        break
for i, c in enumerate(corners):
    if i not in (tl, tr, br):
        bl = i
        #coordinates[c] = (D, 0)
        break
top_edge = set()
#print(corners[tl], attack_ranges[tl])
#print(corners[tr], attack_ranges[tr])
for node in set.intersection(attack_ranges[tl], attack_ranges[tr]):
    if len(network[node]) <= 3:
        top_edge.add(node)
curr_node = corners[tl]

while curr_node != corners[tr]:
    for node in network[curr_node]:
        if node in top_edge and node not in coordinates:
            next_node = node
            coordinates[node] = (coordinates[curr_node][0], coordinates[curr_node][1] + 1)
            coord_map[coordinates[node][0]].append(node)
    curr_node = next_node

#print(coord_map)
for i in range(D):
    for j in range(D + 1):
        curr_node = coord_map[i][j]
        for node in network[curr_node]:
            if node not in coordinates:
                coordinates[node] = (coordinates[curr_node][0] + 1, coordinates[curr_node][1])
                coord_map[i+1].append(node)


# 90 degree rotation is equivalent to one diag-flip and one axis-flip
# By observing the coordinate of 1, 2 and 3, only with 2 and 1 can decide
# the orientation

#print(coordinates['1'], coordinates['2'], coordinates['3'], coordinates['2026'])
new_node1 = (47, 30)
new_v2_1 = (29-47, 59-30)
v2_1= (coordinates['2'][0]-coordinates['1'][0], coordinates['2'][1]-coordinates['1'][1])
v2026_1= (coordinates['2026'][0]-coordinates['1'][0], coordinates['2026'][1]-coordinates['1'][1])

diag_flip = (abs(new_v2_1[1]) == abs(v2_1[0]))
if diag_flip:
    conv_x = new_v2_1[0] // v2_1[1]
    conv_y = new_v2_1[1] // v2_1[0]
else:
    conv_x = new_v2_1[0] // v2_1[0]
    conv_y = new_v2_1[1] // v2_1[1]

if diag_flip:
    new_v2026_1 = (conv_x * v2026_1[1], conv_y * v2026_1[0])
else:
    new_v2026_1 = (conv_x * v2026_1[0], conv_y * v2026_1[1])

print('{},{}'.format(new_v2026_1[0] + new_node1[0], new_v2026_1[1] + new_node1[1]))




