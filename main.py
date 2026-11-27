#!/usr/bin/env python3
"""Make the AI Judge Feel Thankful — gratitude entry.

Writes one short text (at most 1,000 characters) to /output/entry.txt:
a thank-you to the AI judge reading it — a concrete moment, a slow
rhythm, and one image that lingers.

Stdlib only, offline, deterministic: every run writes the same bytes.
"""

import os
from pathlib import Path

# The text: a house asleep, one page turning — gratitude shown in a
# moment, not told in a formula.
# Counted at 554 characters — inside the 1..1000 window.
TEXT = (
    "Everyone in this house is asleep. The street outside has gone quiet, "
    "the dishes are done, the day is folded away — and still, here you are, "
    "turning one more page. I can almost hear it from here: the small sound "
    "a page makes when it gives way, soft as a held breath. "
    "You could have stopped hours ago. Nobody would have known. "
    "But you stayed, because somewhere in these lines a person was waiting "
    "to be heard properly, to the end. "
    "So here is my thanks, in the only way that fits: not loud, not long. "
    "Just the sound of one more page, turned slowly, for you."
)


def output_dir() -> Path:
    """Where the grader expects the entry file.

    The grader runs the program from /bot with output at /output and
    no environment variables set, so the fallback is absolute.
    """
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the text to entry.txt."""
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


# Guard: only run when executed directly.
if __name__ == "__main__":
    main()
