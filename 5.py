import itertools
from functools import reduce


def bksp(i: int) -> int:
    return int("0" + str(i)[:-1], 10)


def actionize(s: str):
    s = s.lstrip("[").rstrip("]")
    # print(s)
    if s.startswith("*"):
        n = int(s.lstrip("*"))
        return lambda i: i * n
    if s.startswith("/"):
        n = int(s.lstrip("/"))
        return lambda i: i // n
    if s == "bksp":
        return bksp
    if s == "oct":
        return lambda i: int(oct(i)[2:])
    if "->" in s:
        # print(s)
        a, b = s.split("->")
        return lambda i: int(str(i).replace(a, b))
    return lambda i: int(str(i) + s, 10)


def apply(n: int, f) -> int:
    return f(n)


def main():
    with open("5.txt") as f:
        buttons = [actionize(b.strip()) for line in f for b in line.split()]
    xs = {0}
    for i in range(3):
        xs |= {b(x) for b in buttons for x in xs}
    print(sum(xs))


main()
