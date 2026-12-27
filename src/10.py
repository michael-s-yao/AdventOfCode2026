#!/usr/bin/python3
from pathlib import Path


def _broadcast(
    starts: tuple[int, ...], moves: list[list[int]], distance: list[int]
) -> int:
    limit = max(distance[p] for p in starts)
    while True:
        q: list[tuple[tuple[int, ...], int]] = [(starts, 0)]
        seen: set[tuple[int, ...]] = set([starts])
        pruned: bool = False
        while len(q):
            positions, steps = q.pop(0)
            remaining = max(distance[p] for p in positions)
            if remaining == 0:
                return steps
            if steps + remaining > limit:
                pruned = True
                continue

            for move in moves:
                nxt = tuple(move[p] for p in positions)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, steps + 1))
        assert pruned
        limit += 1


def num_fewest_inst(board: list[str], broadcast_mode: bool) -> int:
    cells: dict[tuple[int, int], int] = {}
    starts = []
    goals = []
    for i, row in enumerate(board):
        for j, cell in enumerate(row):
            if cell == "#":
                continue
            idx = len(cells)
            cells[i, j] = idx
            if cell == "@":
                starts.append(idx)
            elif cell == "S":
                goals.append(idx)

    moves = [
        [cells.get((i + di, j + dj), idx) for (i, j), idx in cells.items()]
        for di, dj in ((-1, 0), (0, -1), (0, 1), (1, 0))
    ]
    distance = [-1] * len(cells)
    for goal in goals:
        distance[goal] = 0
    while len(goals):
        p = goals.pop(0)
        for move in moves:
            neighbor = move[p]
            if distance[neighbor] == -1:
                distance[neighbor] = distance[p] + 1
                goals.append(neighbor)

    assert all(distance[p] >= 0 for p in starts)
    if broadcast_mode:
        return _broadcast(tuple(starts), moves, distance)
    return sum(distance[p] for p in starts)


def main(input_fn: Path | str = "data/10.txt") -> int:
    boards = Path(input_fn).read_text().strip().split("\n\n")

    for broadcast_mode in (False, True):
        total = 1
        for board in boards:
            total *= num_fewest_inst(board.strip().split(), broadcast_mode)
        print(total)

    return 0


if __name__ == "__main__":
    main()
