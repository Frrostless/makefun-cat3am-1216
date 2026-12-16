"""A cat's middle-of-the-night text, incident-log version.

Premise cluster: the night patrol report. The cat files its
findings as a counted log, each threat downgraded by the
parenthetical that explains it, and the final count is the
thanks it has not received, which turns the report into a bill.
The three counts descend in seriousness and ascend in grievance,
so the smallest number carries the largest complaint.
"""

import os

ENTRY = (
    "incident log: 1 ghost (curtain), 1 intruder (your reflection), "
    "0 thanks received so far."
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
