#!/usr/bin/python3
from pathlib import Path


def read_edges(input_fn: Path | str) -> dict[int, set[int]]:
    edges: dict[int, set[int]] = {}

    for inst in Path(input_fn).read_text().split():
        str_start, str_ends = inst.split("-", 1)
        start: int = int(str_start)
        ends: set[int] = set(map(int, str_ends.split(",")))

        if start not in edges:
            edges[start] = set([])
        edges[start].update(ends)

        for node in ends:
            if node not in edges:
                edges[node] = set([])
            edges[node].add(start)

    return edges


def get_corners(edges: dict[int, set[int]]) -> set[int]:
    corners = set(filter(lambda node: len(edges[node]) == 2, edges.keys()))
    assert len(corners) == 4
    return corners


def min_dist(
    nodeA: int,
    nodeB: int,
    edges: dict[int, set[int]],
    dp: dict[int, dict[int, int]]
) -> int:
    if nodeB in dp.get(nodeA, {}):
        return dp[nodeA][nodeB]
    if nodeA in dp.get(nodeB, {}):
        return dp[nodeB][nodeA]

    if nodeA not in dp and nodeB in dp:
        nodeA, nodeB = nodeB, nodeA

    dists = {nodeA: 0}
    queue = [nodeA]
    while len(queue):
        node = queue.pop(0)
        for neighbor in edges[node]:
            if neighbor not in dists:
                dists[neighbor] = 1 + dists[node]
                queue.append(neighbor)

    dp[nodeA] = dists
    if nodeB not in dists:
        raise ValueError
    return dists[nodeB]


def get_center(edges: dict[int, set[int]]) -> int:
    corners = get_corners(edges)
    dp: dict[int, dict[int, int]] = {node: {} for node in corners}

    for node in edges.keys():
        dists = [min_dist(c, node, edges, dp) for c in corners]
        if all(d == dists[0] for d in dists):
            return node

    return -1


def get_loc(edges: dict[int, set[int]], node: int) -> tuple[int, int]:
    known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    if node in known:
        return known[node]

    corners = get_corners(edges)
    dp: dict[int, dict[int, int]] = {c: {} for c in corners}

    def projection(sign: int) -> int:
        for corner in corners:
            offsets = {
                x + (sign * y) - min_dist(corner, ref, edges, dp)
                for ref, (x, y) in known.items()
            }
            if len(offsets) == 1:
                return min_dist(corner, node, edges, dp) + offsets.pop()
        raise ValueError

    x_plus_y = projection(1)
    x_minus_y = projection(-1)
    return (x_plus_y + x_minus_y) // 2, (x_plus_y - x_minus_y) // 2


def main(input_fn: Path | str = "data/06.txt") -> int:
    edges = read_edges(input_fn)

    print(get_center(edges))

    x, y = get_loc(edges, 2026)
    print(f"{x},{y}")

    return 0


if __name__ == "__main__":
    main()
