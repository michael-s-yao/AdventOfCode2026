#!/usr/bin/python3
from pathlib import Path
from typing import Final


TARGET: Final[int] = 2026


def step(inst: str, acc: int) -> int:
    if " if " in inst:
        inst, cond = inst.split(" if ")
        thresh = int("".join(filter(lambda c: c.isdigit() or c == "-", cond)))
        if cond.startswith("acc > ") and acc <= thresh:
            return acc
        elif cond.startswith("acc < ") and acc >= thresh:
            return acc

    inst = inst.replace("acc = ", "", 1)
    if inst.endswith(" - acc"):
        return int(inst.replace(" - acc", "", 1)) - acc
    elif inst.startswith("acc + "):
        return acc + int(inst.replace("acc + ", "", 1))

    raise NotImplementedError


def unstep(inst: str, targets: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if " if " in inst:
        inst, cond = inst.split(" if ")
        thresh = int("".join(filter(lambda c: c.isdigit() or c == "-", cond)))
    else:
        cond = None
        thresh = None

    inst = inst.replace("acc = ", "", 1)
    if inst.endswith(" - acc"):
        k = int(inst.replace(" - acc", "", 1))
        taken = [(k - hi, k - lo) for lo, hi in reversed(targets)]
    elif inst.startswith("acc + "):
        k = int(inst.replace("acc + ", "", 1))
        taken = [(lo - k, hi - k) for lo, hi in targets]
    else:
        raise NotImplementedError

    if cond is None or thresh is None:
        return taken
    elif cond.startswith("acc > "):
        applied = [(max(lo, thresh + 1), hi) for lo, hi in taken]
        skipped = [(lo, min(hi, thresh)) for lo, hi in targets]
    elif cond.startswith("acc < "):
        applied = [(lo, min(hi, thresh - 1)) for lo, hi in taken]
        skipped = [(max(lo, thresh), hi) for lo, hi in targets]
    else:
        raise NotImplementedError

    def merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
        result: list[tuple[int, int]] = []
        for lo, hi in sorted(intervals):
            if lo > hi:
                continue
            if result and lo <= result[-1][1] + 1:
                start, end = result[-1]
                result[-1] = (start, max(end, hi))
            else:
                result.append((lo, hi))
        return result

    return merge(applied + skipped)


def main(input_fn: Path | str = "data/11.txt") -> int:
    program = Path(input_fn).read_text().strip().splitlines()

    acc: int = TARGET
    for inst in program:
        acc = step(inst, acc)
    print(acc)

    ranges: list[tuple[int, int]] = [(TARGET, TARGET)]
    for inst in reversed(program):
        ranges = unstep(inst, ranges)
    print(sum(hi - lo + 1 for lo, hi in ranges))

    return 0


if __name__ == "__main__":
    main()
