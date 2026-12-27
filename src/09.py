#!/usr/bin/python3
from pathlib import Path


OPENINGS: dict[tuple[int, int], set[str]] = {
    (-1, 0): set("|LJ"),
    (1, 0): set("|F7"),
    (0, -1): set("-7J"),
    (0, 1): set("-FL"),
}


def propagate(
    links: dict[tuple[int, int], set[tuple[int, int]]],
    options: dict[tuple[int, int], set[tuple[int, int]]],
) -> dict[tuple[int, int], set[tuple[int, int]]]:
    q = [p for p, edges in options.items() if edges]
    while len(q):
        p = q.pop(0)
        if (needed := 2 - len(links[p])) not in (0, len(options[p])):
            continue

        for neighbor in options[p]:
            options[neighbor].remove(p)
            if needed:
                links[p].add(neighbor)
                links[neighbor].add(p)
            q.append(neighbor)
        options[p].clear()
    return links


def connected(
    start: tuple[int, int],
    graph: dict[tuple[int, int], set[tuple[int, int]]],
) -> set[tuple[int, int]]:
    seen = {start}
    stack = [start]
    while stack:
        for neighbor in graph[stack.pop()]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return seen


def close_loop(
    links: dict[tuple[int, int], set[tuple[int, int]]],
    options: dict[tuple[int, int], set[tuple[int, int]]],
) -> dict[tuple[int, int], set[tuple[int, int]]]:
    while True:
        propagate(links, options)
        changed: bool = False
        unseen: set[tuple[int, int]] = set(links)
        while len(unseen):
            path = connected(unseen.pop(), links)
            unseen.difference_update(path)
            ends = [p for p in path if len(links[p]) < 2]
            if not ends:
                edges = sum(len(links[p]) for p in path) // 2
                if edges == len(path) == len(links):
                    return links
                raise ValueError

            # Can't join here.
            if len(ends) == 2 and len(path) < len(links):
                a, b = ends
                if b in options[a]:
                    options[a].remove(b)
                    options[b].remove(a)
                    changed = True

        if changed:
            continue

        if sum((i + j) % 2 for i, j in links) * 2 != len(links):
            raise ValueError
        if not len(remaining := [p for p in options if options[p]]):
            raise ValueError
        a = min(remaining, key=lambda p: len(options[p]))
        possible = {p: links[p] | options[p] for p in links}
        if len(connected(a, possible)) != len(links):
            raise ValueError

        b = min(options[a])
        options[a].remove(b)
        options[b].remove(a)
        trial = {p: edges.copy() for p, edges in links.items()}
        trial[a].add(b)
        trial[b].add(a)
        trial_options = {p: edges.copy() for p, edges in options.items()}
        return close_loop(trial, trial_options)


def fill(board: list[list[str]], make_closed: bool) -> list[list[str]]:
    links: dict[tuple[int, int], set[tuple[int, int]]] = {
        (i, j): set([])
        for i, row in enumerate(board)
        for j, cell in enumerate(row)
        if cell != "#"
    }

    options: dict[tuple[int, int], set[tuple[int, int]]] = {
        p: set() for p in links
    }
    for i, j in links:
        cell = board[i][j]
        for (di, dj), traces in OPENINGS.items():
            r, c = i + di, j + dj
            if (r, c) not in links:
                continue
            neighbor = board[r][c]
            if cell == neighbor == ".":
                options[i, j].add((r, c))
            elif (cell == "." or cell in traces) and (
                neighbor == "." or neighbor in OPENINGS[-di, -dj]
            ):
                links[i, j].add((r, c))

    if make_closed:
        links = close_loop(links, options)
    else:
        links = propagate(links, options)

    for (i, j), neighbors in links.items():
        if board[i][j] == "." and len(neighbors) == 2:
            (r1, c1), (r2, c2) = neighbors
            traces = OPENINGS[r1 - i, c1 - j] & OPENINGS[r2 - i, c2 - j]
            board[i][j] = traces.pop()
    return board


def time2print(board: list[list[str]]) -> int:
    trace2us: dict[str, int] = {
        "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13
    }

    total: int = 0
    for i, row in enumerate(board):
        for j, c in enumerate(row):
            total += trace2us.get(c, 0) * (1 + i + (1000 * j))

    return total


def main(input_fn: Path | str = "data/09.txt") -> int:
    board: list[list[str]] = [
        list(row) for row in Path(input_fn).read_text().strip().split("\n")
    ]

    print(time2print(fill(board, make_closed=False)))

    print(time2print(fill(board, make_closed=True)))

    return 0


if __name__ == "__main__":
    main()
