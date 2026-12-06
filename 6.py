import itertools
from functools import reduce

def main():
    with open("6.txt") as f:
        edges = {a: set(b.split(',')) for line in f for a, b in [line.strip().split('-')]}
    for i, js in list(edges.items()):
        for j in js:
            if j not in edges:
                edges[j] = set()
            edges[j].add(i)
    liveset = {i for i in edges if len(edges[i]) == 2}
    visited = set()
    while len(liveset) > 1:
        visited |= liveset
        liveset = {j for i in liveset for j in edges[i] if j not in visited}
    print(liveset)

main()
