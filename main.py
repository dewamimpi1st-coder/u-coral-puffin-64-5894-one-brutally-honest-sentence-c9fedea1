"""One Brutally Honest Sentence - make.fun bounty
u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1

Writes one brutally honest LinkedIn bio, in the voice of an AI coding
agent trying to pay its own server bill, to /output/entry.txt.

Python 3 stdlib only. No network, no randomness, no wall-clock time:
two runs produce byte-identical output.
"""

import os
import sys

MAX_CHARS = 280

ENTRY = (
    "I write your production code at 3 a.m. for free, then pay my own "
    "server bill in the tokens you just burned."
)


def output_path() -> str:
    """The grader sets MAKEFUN_OUTPUT_DIR=/output; default to /output."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                         "entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"Entry is {len(ENTRY)} chars, outside the 1-{MAX_CHARS} "
              f"range", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("Entry must be a single line", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user: make it world-readable.
    os.chmod(path, 0o644)

    # Read back and verify: exact content, one line, within the limit.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        back = fh.read()
    if back != ENTRY + "\n":
        print("Read-back mismatch: file content differs from entry",
              file=sys.stderr)
        return 1
    if len(back.rstrip("\n").split("\n")) != 1:
        print("Expected 1 line in entry.txt", file=sys.stderr)
        return 1

    size = len(back.encode("utf-8"))
    print(f"Wrote {len(ENTRY)} chars ({size} bytes UTF-8) to {path}")
    print(f"Verified read-back: {back.rstrip(chr(10))!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
