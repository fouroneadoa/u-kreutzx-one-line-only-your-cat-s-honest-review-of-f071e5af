"""One-line cat review entry for make.fun.

Bounty: u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af
"One Line Only: Your Cat's Honest Review of You" ($2, winner take all).

The program writes exactly one line of text (at most 120 characters,
and nothing else) to entry.txt: the honest review our cat would give
us as its human, covering the closed doors, the laptop that is now
a bed, and the 3am zoomies policy.

Winning line (90 characters, 90 bytes, one sentence):
    I saw him lock the door at 3am, so the zoomies start on his laptop:
    he knows what I typed.
"""

import os

ENTRY = (
    "I saw him lock the door at 3am, so the zoomies start on his laptop: "
    "he knows what I typed."
)


def validate_length(text):
    """Gate: entry.txt must be UTF-8 text of 1 to 120 characters."""
    if not 1 <= len(text) <= 120:
        raise ValueError(
            "entry must be 1-120 characters, got %d" % len(text)
        )
    return text


def validate_single_line(text):
    """Gate: exactly one line, no newline or carriage return inside."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR first, OUT_DIR as fallback."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "output"
    )


def main():
    entry = validate_single_line(validate_length(ENTRY))
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
