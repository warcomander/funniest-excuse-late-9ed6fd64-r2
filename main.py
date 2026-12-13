"""One line: the funniest excuse for being late.

Deadpan and specific: breakfast achieves sentience and immediately
turns into a career review. The twist is saved for the final clause,
and the punchline lands on the last words.
"""

import os

EXCUSE = (
    "My breakfast burrito achieved sentience "
    "and asked about my five-year plan."
)


def main() -> None:
    line = EXCUSE.strip()
    assert line == EXCUSE and 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and line.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
