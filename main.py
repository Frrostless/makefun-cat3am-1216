"""A cat's middle-of-the-night text, quality-control version.

Premise cluster: the bowl audit with arithmetic. The cat has
counted every piece of kibble, found the defective minority,
eaten around them as evidence, and files the finding as a
quality-control complaint the owner is expected to fix. The two
numbers imply the whole night was spent auditing dinner piece
by piece, which is exactly the labor the complaint rests on.
"""

import os

ENTRY = (
    "counted the kibble: 214 pieces, 3 are the wrong shape. i've "
    "eaten around them. fix your quality control."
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
