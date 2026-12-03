import itertools, functools

def main():
    with open("3.txt") as f:
        rows = [{i for i, c in enumerate(line.strip()) if c == '#'} for line in f]
    n = len(rows)
    score = 0
    for y1, row1 in enumerate(rows):
        for x1 in row1:
            for y2 in range(y1, n):
                for x2 in rows[y2]:
                    if x2 <= x1: continue
                    dx = x2 - x1
                    dy = y2 - y1
                    y3 = y1 + dx
                    if y3 >= n: continue
                    x3 = x1 - dy
                    if x3 < 0: continue
                    if x3 not in rows[y3]: continue
                    y4 = y3 + dy
                    if y4 >= n: continue
                    x4 = x3 + dx
                    if x4 not in rows[y4]: continue

                    score += 1

    print(score)

main()
