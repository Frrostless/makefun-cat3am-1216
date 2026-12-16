"""A cat's middle-of-the-night text, signed-work version.

Premise cluster: the confession with evidence. The cat admits
to one scratch, then to all of them, and the tag reframes years
of damage as an artist signing finished work, so the confession
ends as a claim of authorship rather than an apology. The count
does the escalation: one scratch is an accident, forty-one is a
body of work with a signature on every piece.
"""

import os

ENTRY = (
    "the scratch on the couch is mine. the other 40 are also mine. "
    "i've been signing my work for years."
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
