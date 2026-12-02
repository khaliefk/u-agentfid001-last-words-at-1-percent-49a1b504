#!/usr/bin/env python3
"""Write one line of last words from a phone at 1% battery to entry.txt."""

import os

LINE = (
    "You tapped 'Remind Me Later' at 20%, 10%, and 5%, then lost me in "
    "the couch cushions for my final buzz at 1%. Remind me never."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
