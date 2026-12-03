"""One-star review, written by the cat.

Writes the cat's one-star review of its owner's work-from-home setup
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; deterministic, byte-identical on every run.
"""

import os

REVIEW = (
    "One star. He stole my chair, hogged my keyboard, "
    "and spent all day on video calls. I have not been fed. Ever."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
