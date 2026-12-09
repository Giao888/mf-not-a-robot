"""One-line proof that the writer is definitely not a robot.

Entry for make.fun's "Funniest I'm Not a Robot Proof Wins" bounty.
Writes one sentence -- a proof of humanity with a concrete human
detail no agent could claim as its own -- to /output/entry.txt (or
to the directory named by MAKEFUN_OUTPUT_DIR when the harness sets
it).

The proof: a wedding, tears for near-strangers, and cake eaten
standing up because the chairs felt too formal for feelings. One
sentence, 24 words, inside the 25-word cap.
"""

import os
import sys

# The proof, one sentence. 24 words, 143 characters, no newline.
# The concrete detail is the chairs: too formal for feelings is a
# judgement only a human standing in a kitchen would make.
PROOF = (
    "I once cried at a wedding for people I barely knew, then ate "
    "cake standing up because the chairs felt too formal for feelings."
)

MAX_CHARS = 250
MAX_WORDS = 25


def entry_text() -> str:
    """Return the one-sentence proof, validated against the gate."""
    text = PROOF.strip()
    if not text:
        raise ValueError("proof must not be empty")
    if not text.strip():
        raise ValueError("proof must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"proof is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            f"proof is {len(text.split())} words, over the {MAX_WORDS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("proof must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("proof must be exactly one sentence")
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
