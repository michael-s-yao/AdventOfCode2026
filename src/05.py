#!/usr/bin/python3
from pathlib import Path
from typing import Final


MAX_ALLOWED_OPS: Final[int] = 3


def press(cur: int, op: str, max_digits: int | None = None) -> int:
    assert op[0] == "[" and op[-1] == "]" and len(op) > 2
    assert max_digits is None or max_digits > 0
    op = op[1:-1]

    if op == "bksp":
        res = cur // 10
    elif op == "oct":
        res = int(f"{cur:o}")
    elif "->" in op:
        A, B = op.split("->", 1)
        res = int(str(cur).replace(A, B))
    elif "/" in op:
        res = cur // int(op.replace("/", "", 1))
    elif "*" in op:
        res = cur * int(op.replace("*", "", 1))
    else:
        res = (cur * 10) + int(op)

    if max_digits and len(str(res)) > max_digits:
        return cur
    else:
        return res


def main(input_fn: Path | str = "data/05.txt") -> int:
    ops: list[str] = Path(input_fn).read_text().strip().split()

    reachable: set[int] = set([])
    qa: list[tuple[int, int]] = [(0, 0)]
    while len(qa):
        cur, num_ops = qa.pop(0)
        if cur not in reachable:
            reachable.add(cur)
            if num_ops < MAX_ALLOWED_OPS:
                qa.extend([(press(cur, op), num_ops + 1) for op in ops])
    print(sum(reachable))

    reachable.clear()
    qb: list[int] = [0]
    while len(qb):
        if (cur := qb.pop(0)) not in reachable:
            reachable.add(cur)
            qb.extend([press(cur, op, 4) for op in ops])
    print(sum(reachable))

    return 0


if __name__ == "__main__":
    main()
