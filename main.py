"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes the entry line to entry.txt in the grader's output directory.
"""

import os

ENTRY = (
    "★★☆☆☆ 2:13 a.m., third packet this week, boiled in the mug "
    "he never washes — then he added an egg and called it self-care."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(os.path.abspath(out_dir), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
