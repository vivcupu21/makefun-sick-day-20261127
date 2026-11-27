"""The Funniest Sick-Day Excuse — make.fun entry.

Writes one line, under 200 characters, to $MAKEFUN_OUTPUT_DIR/entry.txt:
the funniest sick-day excuse that can be sent in one breath.

Stdlib only. No network, no randomness, no imports beyond the standard
library. The excuse itself lives in excuse.txt next to this file; this
program reads it and writes it into the output directory, so the graded
bytes are exactly the stored text.
"""

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 200


def read_excuse(source: str) -> str:
    """Read the stored excuse text verbatim (no newline translation)."""
    with open(source, "r", encoding="utf-8", newline="") as handle:
        return handle.read()


def write_entry(destination: str, text: str) -> None:
    """Write the excuse bytes to the output file, LF line endings."""
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def validate(text: str) -> str | None:
    """Return an error message if the entry is out of bounds, else None."""
    stripped = text.strip()
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        return (f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
                f"got {len(stripped)}")
    return None


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "excuse.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    text = read_excuse(source)
    error = validate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    write_entry(destination, text)
    print(f"wrote {len(text.strip())} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
