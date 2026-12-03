import itertools, functools

def main():
    with open("3.txt") as f:
        rows = [{i for i, c in enumerate(line.strip()) if c == '#'} for line in f]
    n = len(rows)
    score = 0
    for y, row1 in enumerate(rows):
        for x1, x2 in itertools.combinations(row1, 2):
            d = abs(x1 - x2)
            if y+d >= n:
                continue
            row2 = rows[y+d]
            if x1 in row2 and x2 in row2:
                score += 1
    print(score)

main()
