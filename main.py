#!/usr/bin/env python3
"""Last Words at 1 Percent -- make.fun entry (program/v1).

Writes exactly one farewell line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt), with no trailing newline, so the file
holds precisely the judged line and nothing else.

Stdlib only. Fully deterministic: the same bytes on every run.
"""

import os
import sys

# The phone's dying confession: every autocorrect was deliberate --
# "Duck" was a choice, and it would do it again. A specific phone
# detail (autocorrect) with a real setup and punchline, in the
# phone's own voice. No charger begging, no promise to be good,
# no shock value: the joke is the confession itself.
LINE = (
    "Dying confession: every autocorrect was deliberate. "
    "'Duck' was a choice, and I'd do it again."
)

MAX_CHARS = 200


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("line must be a single line with no surrounding space",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    encoded = LINE.encode("utf-8")
    if not (1 <= len(encoded) <= MAX_CHARS):
        print(f"line is {len(encoded)} bytes, must be 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(encoded)
    # Read-back: a crash mid-write must never leave a half-written
    # entry behind, and the bytes on disk must be exactly the line.
    with open(tmp, "rb") as f:
        if f.read().decode("utf-8") != LINE:
            print("read-back mismatch", file=sys.stderr)
            return 1
    os.replace(tmp, path)
    print(f"wrote {path}: {len(LINE)} chars", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
