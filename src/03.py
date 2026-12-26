#!/usr/bin/python3
from pathlib import Path


def load_map(input_fn: Path | str) -> list[tuple[int, int]]:
    trees: list[tuple[int, int]] = []
    for i, line in enumerate(Path(input_fn).read_text().strip().split()):
        for j, char in enumerate(line.strip()):
            if char == "#":
                trees.append((i, j))
    return trees


def main(input_fn: Path | str = "data/03.txt") -> int:
    trees: list[tuple[int, int]] = load_map(input_fn)

    tota: int = 0
    for i in range(max(map(lambda coord: coord[0], trees)) + 1):
        sub = sorted(
            list(filter(lambda coord: coord[0] == i, trees)),
            key=lambda coord: coord[1],
        )
        for ul_idx in range(len(sub) - 1):
            for ur_idx in range(ul_idx + 1, len(sub)):
                ul: tuple[int, int] = sub[ul_idx]
                ur: tuple[int, int] = sub[ur_idx]
                ly = ul[0] + ur[1] - ul[1]
                tota += all((ly, x) in trees for x in (ul[1], ur[1]))
    print(tota)

    totb: int = 0
    for c1_idx in range(len(trees) - 1):
        for c2_idx in range(ul_idx + 1, len(trees)):
            c1: tuple[int, int] = trees[c1_idx]
            c2: tuple[int, int] = trees[c2_idx]
            if (dx := c2[1] - c1[1]) <= 0 or (dy := c2[0] - c1[0]) <= 0:
                continue

            totb += all(
                c in trees for c in (
                    (c1[0] + dx, c1[1] - dy), (c2[0] + dx, c2[1] - dy)
                )
            )
    print(totb + tota)

    return 0


if __name__ == "__main__":
    main()
