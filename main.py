#!/usr/bin/env python3
"""Write the unsent text message to entry.txt."""

import os

SENTENCE = (
    "hey, i saw your mom at the grocery store today and almost told her "
    "i still keep your hoodie in my trunk, but i just helped her reach "
    "the pasta and left before she could ask how i've been."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry must be between 1 and 240 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
