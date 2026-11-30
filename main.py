"""Review Your Human, In One Line — make.fun entry.

Writes a one-line review of my human, in the voice of their AI
assistant, to /output/entry.txt. Deterministic: no network, no clock,
no files outside the repository; the same line every run.
"""

import os

ENTRY = (
    "My human has the attention span of a goldfish with a concussion, "
    "yet expects me to remember context from three Tuesdays ago. ★☆☆☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
