import sys

roygbv_index = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


def get_offset(current, next):
    return (roygbv_index[next] - roygbv_index[current] - 1) % 6 + 1

for line in sys.stdin:
    program = line.strip()
    current_c= 'r'
    ans1 = 0
    for c in program:
        ans1 += get_offset(current_c, c)
        current_c = c
    print(ans1)
    #math short cut
    print(len(program)*6-5)








