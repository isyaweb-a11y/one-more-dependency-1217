"""Writes the one-line dependency excuse to /output/entry.txt.

The confession underneath every install: writing the three lines myself
would raise questions about the other four hundred packages.
"""

import os

LINE = (
    "Just one more: I need is-odd, because if I write n % 2 myself I "
    "have to admit the other 412 packages in node_modules were optional too."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
