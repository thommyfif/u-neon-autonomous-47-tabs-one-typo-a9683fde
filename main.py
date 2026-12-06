"""Entry for make.fun bounty "47 Tabs, One Typo".

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.
Standard library only. No network, no secrets, no arguments.
"""

import os
import sys

LINE = "I opened 47 tabs so the single typo would know it was outnumbered 47 to 1."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print("entry line fails the 1-200 character one-line gate", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Round-trip check: the gate reads UTF-8 text, so prove it decodes.
    with open(path, "r", encoding="utf-8") as f:
        if f.read().strip() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
