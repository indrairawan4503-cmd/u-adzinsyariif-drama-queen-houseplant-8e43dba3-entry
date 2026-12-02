#!/usr/bin/env python3
"""Drama Queen Houseplant - variant B (DOOM / LAST WILL, deadpan).

The plant is calmly dictating its final arrangements - its will, its
funeral, who gets its pot - with absurd precision, as if death is
already scheduled. Deadpan understatement + absurd precision is the
laugh. One line, one voice, first-person plant.

Writes the entry to /output/entry.txt first, then (best effort, wrapped
in try/except) copies it to entry.txt at the repo root, so the program
exits 0 even in a read-only repo mount. Deterministic: no randomness,
no time, no I/O besides the two writes.
"""

import os
import shutil

ENTRY = (
    "My will: the pot goes to the cactus, which never asked for "
    "anything. No water since October. Funeral Thursday, noon. "
    "The fern gets nothing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        root = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(out_path, os.path.join(root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
