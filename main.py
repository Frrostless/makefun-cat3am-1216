"""A cat's middle-of-the-night text, final-window version.

Premise cluster: the red dot incident report. The cat has secured
the hallway and demands tuna, no questions asked.
"""

import os

ENTRY = (
    "it's 3am. the red dot was here. i have secured the hallway. "
    "bring tuna and do not ask questions."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
