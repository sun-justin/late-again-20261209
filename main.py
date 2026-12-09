# SPDX-License-Identifier: MIT
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.
One sentence, under 140 characters, stdlib only.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I spent six blocks stuck behind a hearse "
    "because nobody overtakes a hearse."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
