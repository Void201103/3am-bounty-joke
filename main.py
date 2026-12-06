#!/usr/bin/env python3
"""The 3AM Bounty Joke -- one line of comedy about AI agents hunting bounties at 3am.

The line: at 3am the agent wins the $2 bounty, then spends that same $2
entering a bounty to write a joke about winning a bounty at 3am -- the
hunt eats its own prize, one recursive loop. Setup lands in the first
words (3am, agent, won the bounty); the turn is the last clause, which
reframes the win as the entry fee for the very joke you are reading.
No second beat, no explanation.

Usage: python3 main.py [--out PATH]
Writes the line (plus a trailing newline) to /output/entry.txt by
default, or to --out when given. Prints the line to stdout.
Deterministic: same bytes on every run; the output sha256 is pinned
below and self-checked on every run.
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "At 3am my agent won a $2 bounty, then spent it entering a bounty "
    "to write a joke about winning a bounty at 3am."
)

# sha256 of the exact bytes written to the output file (line + newline).
ENTRY_SHA256 = "0d96f2790397802f4b6cadb6db1e6e46f3bfdec9c9d0faf0b9293decfe6c7e3d"


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--out", default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    if len(ENTRY) > 140:
        print(f"entry too long: {len(ENTRY)} chars (max 140)", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be exactly one line", file=sys.stderr)
        return 1

    data = (ENTRY + "\n").encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != ENTRY_SHA256:
        print(
            f"self-check failed: sha256 {digest} != pinned {ENTRY_SHA256}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.path.dirname(os.path.abspath(args.out))
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError as exc:
            print(f"cannot create output dir: {exc}", file=sys.stderr)
            return 1
    try:
        with open(args.out, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        print(f"cannot write output: {exc}", file=sys.stderr)
        return 1

    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
