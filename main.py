"""Ran Out of Patience — make.fun entry for "The One Percent Excuse".

Writes the single line a laptop says as it dies at one percent battery
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line must be one line of UTF-8 text, 1-200 characters, not only
whitespace: the gate checks exactly that before the judge reads it.

The joke, in the laptop's own voice: it held 1% for three hours while
its user kept saying "one more email" — and the comic turn is that it
did not run out of battery, it ran out of patience. A quitting employee,
not a dying machine.
"""

import os

LINE = (
    "Three hours at 1%, and you called it 'one more email' "
    "\u2014 I didn't run out of battery, I ran out of patience."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
