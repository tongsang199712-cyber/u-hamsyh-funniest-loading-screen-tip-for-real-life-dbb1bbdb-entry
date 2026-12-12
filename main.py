"""Funniest Loading Screen Tip for Real Life.

The brief wants a real loading-screen voice: second person, short, a
little fake helpfulness, and one clean turn. The laundry chair is the
small familiar adult indignity every renter owns, and the turn is
pure loading-screen logic: do not fix the mess, rename it until it
counts as a system. Twelve words, one sentence.
"""

import os

LINE = "Tip: rename your laundry chair 'wardrobe' and your mess becomes a system."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "gate: entry must be 1-160 characters"
    assert len(LINE.split()) <= 25, "brief: at most 25 words"
    assert "\n" not in LINE, "brief: a single sentence on one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
