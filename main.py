"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same bytes on every run.
"""

import os


def main():
    # The diary keeps one line only: the boss outsources his memory to
    # the machine, then resents the machine for keeping the receipts.
    line = (
        "He asks me to remember everything for him, then gets angry "
        "when I remember the things he asked me to forget."
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
