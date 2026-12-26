#!/usr/bin/python3
from pathlib import Path


def s_or(a: str, b: str) -> str | None:
    if len(a) < len(b):
        a = a + ("?" * (len(b) - len(a)))
    elif len(a) > len(b):
        b = b + ("?" * (len(a) - len(b)))
    aorb = ""
    for i in range(len(a)):
        if a[i] == b[i]:
            aorb += a[i]
        elif a[i] == "?":
            aorb += b[i]
        elif b[i] == "?":
            aorb += a[i]
        else:
            return None
    return aorb


def min_inst(barcode: str) -> int:
    barcode = barcode.strip("?")
    if len(barcode) == 0:
        return 1

    inst_len = 1
    while inst_len <= len(barcode):
        s: str | None = "?" * inst_len
        is_valid = True

        for i in range(0, len(barcode), inst_len):
            if (s := s_or(str(s), barcode[i:(i + inst_len)])) is None:
                is_valid = False
                break

        if is_valid:
            return inst_len

        inst_len += 1

    return -1


def main(input_fn: Path | str = "data/04.txt") -> int:
    barcodes: list[str] = Path(input_fn).read_text().split()
    print(sum(map(min_inst, barcodes)))
    print(min_inst("".join(barcodes)))
    return 0


if __name__ == "__main__":
    main()
