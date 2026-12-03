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
import tempfile

MAX_CHARS = 200

LINE = (
    "Three hours at 1% while you kept saying 'one more email' "
    "\u2014 I didn't run out of battery, I ran out of patience."
)


def validate(text: str) -> str:
    """Gate: one non-blank line of 1-200 characters, else fail loudly."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def write_atomic(path: str, text: str) -> None:
    """Write to a temp file in the same directory, then rename into place,
    so a crash can never leave a half-written entry.txt behind."""
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_atomic(os.path.join(out_dir, "entry.txt"), text)


if __name__ == "__main__":
    main()
