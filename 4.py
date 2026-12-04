import itertools


def cost(s: str) -> int:
    if set(s) == {'?'}:
        return 1
    needed = set(s) - {'?'}
    # print(s, needed)
    for i in range(1, len(s)):
        for p in itertools.product(*[needed for _ in range(i)]):
            if all(sc == "?" or pc == sc for pc, sc in zip(itertools.cycle(p), s)):
                # print(p, s)
                return i
    # print(s)
    return len(s)

def main():
    with open("4.txt") as f:
        rows = [line.strip() for line in f]
    print(sum(cost(line) for line in rows))

main()
