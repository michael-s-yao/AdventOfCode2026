#!/usr/bin/python3
from itertools import combinations
from pathlib import Path


def find_shovel_and_X(
    input_fn: Path | str
) -> tuple[tuple[int, int], tuple[int, int]]:
    locs: set[str] = set(Path(input_fn).read_text().split("\n"))

    seen: dict[str, str] = {}
    mids: dict[tuple[str, str], str] = {}
    ends: dict[tuple[str, str], str] = {}
    moves: dict[tuple[int, int], set[tuple[str, str]]] = {}
    for loc in locs - {""}:
        name, clue = loc.split(" is ", 1)
        if clue.startswith("between "):
            a, b = clue.removeprefix("between ").split(" and ", 1)
            if (a, b) not in mids:
                mids[(a, b)] = name
            other = mids[(a, b)]
            mids[b, a] = other
            for endpoint, opposite in ((a, b), (b, a)):
                prev = ends.setdefault((name, endpoint), opposite)
                if prev != opposite:
                    locs.add(f"{opposite} is 0,0 from {prev}")
        else:
            if clue not in seen:
                seen[clue] = name
            other = seen[clue]
        if name != other:
            locs.add(f"{name} is 0,0 from {other}")
            if (0, 0) not in moves:
                moves[(0, 0)] = set([])
            moves[(0, 0)].update(((name, other), (other, name)))

        if " from " in clue:
            delta, ref = clue.split(" from ", 1)
            dx, dy = map(int, delta.split(","))
            if (dx, dy) not in moves:
                moves[(dx, dy)] = set([])
            moves[(dx, dy)].add((ref, name))
            if (-dx, -dy) not in moves:
                moves[(-dx, -dy)] = set([])
            moves[(-dx, -dy)].add((name, ref))

    # Moving both endpoints by the same offset moves their midpoint by it too.
    for (dx, dy), pairs in moves.items():
        for (a, c), (b, d) in combinations(pairs, 2):
            if (a, b) in mids and (c, d) in mids:
                locs.add(f"{mids[c, d]} is {dx},{dy} from {mids[a, b]}")

    coords: dict[str, tuple[int, int]] = {}

    to_remove: set[str] = set([])
    while "SHOVEL" not in coords or "X" not in coords:
        for loc in locs:
            if len(loc) == 0:
                to_remove.add(loc)
            elif " is at " in loc:
                val, xy = loc.split(" is at ", 1)
                s_x, s_y = xy.split(",", 1)
                coords[val] = (int(s_x), int(s_y))
                to_remove.add(loc)
            elif "from" in loc:
                val_dxy, ref = loc.split(" from ", 1)
                val, dxy = val_dxy.split(" is ", 1)
                s_dx, s_dy = dxy.split(",", 1)
                dx, dy = int(s_dx), int(s_dy)

                if ref not in coords:
                    if val not in coords:
                        continue
                    val, ref = ref, val
                    dx, dy = -dx, -dy

                coords[val] = (coords[ref][0] + dx, coords[ref][1] + dy)
                to_remove.add(loc)
            elif " is between " in loc:
                val, refXY = loc.split(" is between ", 1)
                refX, refY = refXY.split(" and ", 1)
                if val in coords and (refX in coords) != (refY in coords):
                    if refY in coords:
                        refX, refY = refY, refX

                    mx, my = coords[val]
                    x, y = coords[refX]
                    coords[refY] = (2 * mx - x, 2 * my - y)
                    to_remove.add(loc)
                    continue
                if refX not in coords or refY not in coords:
                    continue
                coords[val] = (
                    (coords[refX][0] + coords[refY][0]) // 2,
                    (coords[refX][1] + coords[refY][1]) // 2,
                )
                to_remove.add(loc)
            else:
                raise ValueError(loc)

        assert len(to_remove)
        locs = locs - to_remove
        to_remove.clear()

    return coords["SHOVEL"], coords["X"]


def main(input_fn: Path | str = "data/07.txt") -> int:
    (shovel_x, shovel_y), (X_x, X_y) = find_shovel_and_X(input_fn)
    print(f"{shovel_x},{shovel_y}")
    print(f"{X_x},{X_y}")
    return 0


if __name__ == "__main__":
    main()
