"""A cat's middle-of-the-night text, procurement-audit version.

Premise cluster: the cat audits the owner's spending. Two prices
that can be checked against each other, the cat's own sleeping
habits as the evidence, and a meeting request as the tag, so the
text reads like a household expense review filed at night. The
expensive item is the one in use and the cheap one is ignored,
which is the whole audit finding in a single comparison.
"""

import os

ENTRY = (
    "quick audit: you bought a $900 couch i sleep on and a $40 bed "
    "i don't. we need to talk about procurement."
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
