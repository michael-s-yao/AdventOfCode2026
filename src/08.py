#!/usr/bin/python3
from math import isqrt
from pathlib import Path


def read_input(input_fn: Path | str) -> dict[str, int | str]:
    data = {}
    for line in Path(input_fn).read_text().strip().split("\n"):
        key, val = line.strip().split(": ", 1)
        key = key.replace("Password ", "", 1).casefold()
        data[key] = str(val) if key == "seed" else int(val)
    return data


def step(s: str, n: int) -> str:
    assert len(s) >= n
    return s + s[(n - 1):((2 * n) - 1)][::-1]


def get_password(seed: str, start: int, length: int) -> str:
    assert seed
    assert start >= 0
    assert length >= 1

    if len(seed) == 1:
        return seed * length

    def char_at(index: int) -> str:
        while index >= len(seed):
            pos = index - len(seed)
            # Find the largest k with k * (k + 1) // 2 <= pos.
            k = (isqrt(8 * pos + 1) - 1) // 2

            offset = pos - k * (k + 1) // 2

            # Step k + 1 appends s[k:(2 * k +1)][::-1] starting at index 2 * k.
            index = 2 * k - offset
        return seed[index]

    return "".join(char_at(i) for i in range(start - 1, start - 1 + length))


def main(input_fn: Path | str = "data/08.txt") -> int:
    data = read_input(input_fn)

    for offset in (0, 100000000000000):
        print(
            get_password(
                str(data["seed"]),
                int(data["start"]) + offset,
                int(data["length"]),
            )
        )

    return 0


if __name__ == "__main__":
    main()
