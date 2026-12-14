"""Entry for make.fun bounty: The Funniest Excuse You Overslept With.

Writes the one-line oversleeping excuse to /output/entry.txt.
"""

import os

LINE = (
    "My 6-kilo cat Miso pinned me at 7; I begged for parole, "
    "she denied it, then added two hours for good behaviour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
