"""Funniest one-line excuse a sleepy person could give their alarm
while asking for five more minutes of sleep.

Standalone one sentence, under 200 characters. Angle: treat the alarm
like a coworker and ask it to cover your shift just this once.
"""

import os

LINE = (
    "Cover my shift for five more minutes and I'll owe you one — "
    "I'll even tell everyone you asked nicely, not screamed in my ear."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
