#!/usr/bin/python3
from itertools import combinations
from pathlib import Path


def connect(
    grid: list[str],
    rooms: dict[str, list[tuple[tuple[int, int], tuple[int, int], int]]],
    size: int,
) -> list[tuple[tuple[int, int], tuple[int, int], int]]:
    graph: dict[tuple[int, int], list[tuple[tuple[int, int], int]]] = {}
    for i, row in enumerate(grid):
        for j, name in enumerate(row):
            for (r1, c1), (r2, c2), cost in rooms[name]:
                a = ((i * size) + r1, (j * size) + c1)
                b = ((i * size) + r2, (j * size) + c2)
                if a not in graph:
                    graph[a] = []
                graph[a].append((b, cost))
                if b not in graph:
                    graph[b] = []
                graph[b].append((a, cost))

    bounds = (0, len(grid) * size)
    doors: set[tuple[int, int]] = {
        p for p in graph if p[0] in bounds or p[1] in bounds
    }
    paths: list[tuple[tuple[int, int], tuple[int, int], int]] = []
    while len(doors):
        start = doors.pop()
        pending: dict[tuple[int, int], int] = {start: 0}
        seen: set[tuple[int, int]] = set()
        while pending:
            p = min(pending, key=lambda point: pending[point])
            dist = pending.pop(p)
            seen.add(p)
            if p in doors:
                paths.append((start, p, dist))
            for neighbor, cost in graph[p]:
                if neighbor in seen:
                    continue
                candidate = dist + cost
                if neighbor not in pending or candidate < pending[neighbor]:
                    pending[neighbor] = candidate
    return paths


def fewest_steps(schematic: str, expansions: int = 8) -> int:
    recursive: dict[str, list[str]] = {}
    mundane: dict[str, list[str]] = {}
    for block in schematic.strip().split("\n\n\n"):
        header, template, floor = block.split("\n\n")
        name = header.split('"')[1]
        recursive[name] = template.split()
        mundane[name] = floor.split()

    # Double coordinates so adjacent cells share integer edge midpoints.
    size = 2
    doors = [(0, 1), (1, 2), (2, 1), (1, 0)]
    rooms: dict[str, list[tuple[tuple[int, int], tuple[int, int], int]]] = {
        "#": [],
        ".": [(a, b, 1) for a, b in combinations(doors, 2)],
    }

    for grids in [mundane] + [recursive] * (expansions + 1):
        rooms = {
            name: connect(grid, rooms, size) for name, grid in grids.items()
        }
        size *= len(grids["T"])

    return min(
        cells - 1
        for (_, c1), (_, c2), cells in rooms["T"]
        if {c1, c2} == {0, size}
    )


def main(input_fn: Path | str = "data/12.txt") -> int:
    print(fewest_steps(Path(input_fn).read_text()))
    return 0


if __name__ == "__main__":
    main()
