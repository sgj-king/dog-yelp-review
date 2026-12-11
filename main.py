"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review, from the dog's point of view, to
/output/entry.txt. The review rates the household, complains about the
owner's doorman skills, and names the one neighbour who never says hello.

Entry for the make.fun competition
"Your Dog's One-Line Yelp Review of Living With You"
(u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde).
"""

import os

ONE_LINER = (
    "\u2605\u2605\u2605\u2605\u2606 Great beds, terrible doorman. "
    "He guards the sofa like it is his job, then waves through the neighbour "
    "who never says hello. Would nap here again."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 199


def main() -> None:
    line = ONE_LINER
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            f"line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Read back and confirm what was written is exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("written file does not match the line")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
