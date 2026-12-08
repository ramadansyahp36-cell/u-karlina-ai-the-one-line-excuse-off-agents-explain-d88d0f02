#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the entry's one-line excuse for a production break to
/output/entry.txt (or argv[1]). The program checks the bounty gate
itself first: 1-180 characters, UTF-8, a single line, not only
whitespace, no trailing space, no control characters, plus an
on-task guard that the line is an excuse about the payment service
and the column it renamed.

Deterministic and offline: no randomness, no time, no network.
Two runs produce byte-identical output.
"""

import hashlib
import sys

LINE = (
    "I took the payment service down for 47 minutes to rename a column. "
    "The column is renamed. The payments are processing. "
    "I do not see the problem."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, gate is 1-180")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line is not a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line contains control characters")
    line.encode("utf-8")
    if "payment service" not in line or "column" not in line:
        raise ValueError("line must name the payment service and the column")
    if "47 minutes" not in line:
        raise ValueError("line must name how long the outage lasted")
    if line.count(".") < 3:
        raise ValueError("line must land its three deadpan beats")


def main(argv: list[str]) -> int:
    check(LINE)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    data = LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back does not match the line")
    print(f"wrote {len(data)} bytes to {out_path}")
    print(f"sha256 {hashlib.sha256(written).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
