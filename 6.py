import itertools
from functools import reduce


def main():
    with open("6.txt") as f:
        edges = {
            a: set(b.split(",")) for line in f for a, b in [line.strip().split("-")]
        }
    for i, js in list(edges.items()):
        for j in js:
            if j not in edges:
                edges[j] = set()
            edges[j].add(i)
    corners = {i for i in edges if len(edges[i]) == 2}
    borders = {i for i in edges if len(edges[i]) == 3}
    liveset = corners | borders
    layer = {}
    layers = {}
    layer_i = 0
    visited = set()
    while len(liveset) > 1:
        layers[layer_i] = liveset
        for i in liveset:
            layer[i] = layer_i
        layer_i += 1
        visited |= liveset
        liveset = {j for i in liveset for j in edges[i] if j not in visited}
    middle = next(iter(liveset))
    layer[middle] = layer_i
    layers[layer_i] = liveset
    layer_corners = {i for i in edges if all(layer[j] <= layer[i] for j in edges[i])}

    # print(layer['1'], layer['2'], layer['3'], layer[middle], layer['2026']) # 4 7 4 20 9
    # 20 is 1x1, 19 is 3x3, ..., 4 is 33x33, 7 is 27x27
    # 47,30 x 56,35 is 9x5 so i can clearly find a corner between them on that layer and know its coords
    def bfs_distance(i, j, subset=None):
        ks = {i}
        vis = set()
        for d in itertools.count(0):
            if j in ks:
                return d
            vis |= ks
            ks = {l for k in ks for l in edges[k] if subset is None or l in subset}

    # l4corners = {i for i in layer_corners if layer[i] == 4}
    # print({i: bfs_distance('1', i, layers[4]) for i in l4corners}) # 1142: 9
    # therefore 1142 is at 56,30
    # print({i for i in layer_corners & layers[5] if bfs_distance('1142', i) == 2}) # 273
    # print({i: bfs_distance('1142', i) for i in corners}) # 723: 8
    # l7corners = layers[7] & layer_corners
    # print({i: (bfs_distance('2', i, layers[7]), bfs_distance('1142', i)) for i in l7corners}) # {'1301': (50, 6), '340': (2, 58)
    # print(bfs_distance('3', '1301'))
    # 1301 is 56+-3,30+-3
    # 340 is
    # print({i: bfs_distance('1', i) for i in layer_corners & layers[4]}) # {'819': 23, '1142': 9,
    # 819 is 24,30
    print({i: bfs_distance('2026', i) for i in {'1','2','3','1142', '819'}}) # {'1142': 47, '2': 9, '3': 42, '819': 39, '1': 38}

    # !wa abs(x-47)+abs(y-30)==38 && abs(x-29)+abs(y-59)==9 && 42==abs(x-56)+abs(y-35) && 39==abs(x-24)+abs(y-30)


main()
