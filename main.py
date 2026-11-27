"""The Funniest Sick-Day Excuse — make.fun entry.

Writes one line, under 200 characters, to $MAKEFUN_OUTPUT_DIR/entry.txt:
the funniest sick-day excuse that can be sent in one breath.

Stdlib only. No network, no randomness, no imports beyond the standard
library. The excuse itself lives in excuse.txt next to this file; this
program only copies it into the output directory, so the graded bytes are
exactly the stored text.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "excuse.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(source, destination)
    with open(destination, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not (1 <= len(text.strip()) <= 200):
        print(f"entry must be 1-200 characters, got {len(text.strip())}",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text.strip())} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
