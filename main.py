"""A cat's middle-of-the-night text, champion version.

Premise cluster: the bowl audit as a loan. Dinner arrived late
by a counted number of minutes, so the cat applies interest to
the debt and itemizes the repayment as dinner plus exactly one
apology shrimp, a settlement no owner can argue with. The legal
parenthetical around the one makes the shrimp read like a line
item in a contract the owner has already signed by being late.
"""

import os

ENTRY = (
    "dinner was 12 minutes late so i've added interest. you now "
    "owe me dinner plus one (1) apology shrimp."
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
