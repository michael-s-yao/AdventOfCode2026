#!/usr/bin/python3
from pathlib import Path
from typing import Final


PAT: Final[str] = "roygbv"


def compute_distance(s: str) -> int:
    distance: int = 0
    cur: str = "r"
    for dst in s:
        if dst == cur:
            distance += len(PAT)
        else:
            distance += (PAT.index(dst) - PAT.index(cur)) % len(PAT)
        cur = dst
    return distance


def main(input_fn: Path | str = "data/02.txt") -> int:
    inst: str = Path(input_fn).read_text().strip().casefold()
    print(compute_distance(inst))

    max_inst: str = "".join(
        sorted(
            list(inst),
            key=lambda c: (PAT[1:] + PAT[0]).index(c),
            reverse=True,
        )
    )
    print(compute_distance(max_inst))

    return 0


if __name__ == "__main__":
    main()
