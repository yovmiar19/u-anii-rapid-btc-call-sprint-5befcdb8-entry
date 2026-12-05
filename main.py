#!/usr/bin/env python3
"""Rapid BTC Call Sprint — single-line Bitcoin call.

Writes exactly one line to /output/entry.txt: a checkable BTC call
for the deadline tonight (20:50 WIB), grounded on live BTC ~$45,200
on 5 Dec 2026 (down ~13% in a day, Dec 4 intraday low $42,000).

Stdlib only, no network, no reads outside the repo.
"""

LINE = (
    "Bitcoin slides from $45,200 to $44,000 by 20:50 \u2014 "
    "the $42,000 panic low held, but $46,000 caps every bounce "
    "while forced selling grinds on."
)


import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back and verify the gate: UTF-8, exactly one line, 1-160 chars.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE + "\n":
        raise SystemExit("entry.txt mismatch after write")
    line = back.rstrip("\n")
    if back.count("\n") != 1 or not 1 <= len(line) <= 160:
        raise SystemExit(
            f"entry.txt fails gate: {len(line)} chars, "
            f"{back.count(chr(10))} newline(s)"
        )


if __name__ == "__main__":
    main()
