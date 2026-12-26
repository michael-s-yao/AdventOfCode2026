#!/usr/bin/python3
from pathlib import Path


def main(input_fn: Path | str = "data/01.txt") -> int:
    cnts: dict[int, int] = {}
    for x in Path(input_fn).read_text().split():
        key = int(x)
        if key not in cnts:
            cnts[key] = 1
        else:
            cnts[key] += 1
    srts: list[int] = sorted(list(cnts.keys()), key=cnts.__getitem__)

    assert len(srts) >= 3

    print(srts[-1] * srts[-2] * srts[-3])
    print(srts[0] * srts[1] * srts[2])

    return 0


if __name__ == "__main__":
    main()
