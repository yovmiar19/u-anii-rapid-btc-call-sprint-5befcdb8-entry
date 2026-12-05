#!/usr/bin/env python3
"""Rapid BTC Call Sprint — single-line Bitcoin call.

Writes exactly one line to /output/entry.txt: a checkable BTC call
for the deadline tonight (20:50 WIB), retargeted after the $44,000
line died — BTC crashed through $44,000 on the afternoon of 5 Dec
2026, trading ~$42,600 at revision time. This morning's flush low
was $41,679 (verified from the Coinbase candle). The new $41,000
target is a fresh low under the flush: stops sitting under the
flush low trigger a liquidation cascade. Opus gate-1 (retargeting)
ranked this line #1; mock GLM split 1-1 with $41,000 winning on
margin (3) over $40,000 (2).

Stdlib only, no network, no reads outside the repo.
"""

LINE = "BTC hits $41,000 by 20:50 WIB as stops under this morning's flush low trigger a liquidation cascade."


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
