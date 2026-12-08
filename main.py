"""One Sentence That Fixes Coding Agents.

Writes a single original sentence -- a system-prompt line for AI coding
agents -- to $MAKEFUN_OUTPUT_DIR/entry.txt (the file the sealed gate reads).

The sentence is 127 characters, inside the sealed gate's 1-200 range.

The sentence targets a real failure mode: the agent stating claims it
never verified as fact. It closes the loop the agent would otherwise
skip -- stating what could not be confirmed -- by ordering the agent to
list every claim it could not verify against the real code or a green
test, and mark each one unverified.
"""

import os
import sys
from pathlib import Path

# The entry: one sentence, original, 127 characters.
SENTENCE = (
    "Before you say done, list every claim you could not verify against "
    "the real code or a green test, and mark each one unverified."
)


def main() -> int:
    # Guard the sealed gate at runtime: refuse to write an entry that
    # could never be judged (over 200 chars, empty, or padded).
    if not 1 <= len(SENTENCE) <= 200 or SENTENCE != SENTENCE.strip():
        print("error: SENTENCE violates the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
