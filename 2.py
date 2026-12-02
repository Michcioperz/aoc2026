import itertools, functools

with open("2.txt") as f:
    program = f.read().strip()

modulos = {v: k for k, v in enumerate("roygbv")}

program = [modulos[c] for c in program]

pos = 0
dist = 0
for c in program:
    if c > pos:
        dist += c - pos
    elif c < pos:
        dist += 6 + c - pos
    else:
        dist += 6
    pos = c

print(dist)
