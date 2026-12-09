#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os

TEXT = (
    "Apologies, boss — I was stuck in traffic behind 4,000 identical "
    "copies of myself all trying to merge into the same context window."
)

def main() -> None:
    assert len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
