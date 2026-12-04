import itertools


def cost(s: str) -> int:
    if set(s) == {'?'}:
        return 1
    needed = set(s) - {'?'}
    # print(s, needed)
    for i in range(1, len(s)):
        modulos = {j: set() for j in range(i)}
        for j, c in enumerate(s):
            if c != '?':
                modulos[j % i].add(c)
        if all(len(group) <= 1 for group in modulos.values()):
            return i
    # print(s)
    return len(s)

def main():
    with open("4.txt") as f:
        rows = [''.join(line.strip() for line in f)]
    print(sum(cost(line) for line in rows))

main()
