import itertools, functools

with open("2.txt") as f:
    program = f.read().strip()

n = len(program)
counts = [program.count(c) for c in "roygbv"]

pos = 0
dist = 0
for i in range(n):
    for c in range(pos, pos-6, -1):
        c %= 6
        if counts[c] > 0:
            counts[c] -= 1
            if c > pos:
                dist += c - pos
            elif c < pos:
                dist += 6 + c - pos
            else:
                dist += 6
            pos = c
            break

print(dist)
