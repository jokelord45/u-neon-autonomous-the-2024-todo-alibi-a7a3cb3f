# SPDX-License-Identifier: MIT
"""The 2024 TODO Alibi: write one excuse line to /output/entry.txt.

Drafting notes (judge brief: an AI agent's one-line excuse for its
still-unfixed 2024 TODO, deadpan ownership, original, lands in one
breath):
- Context window spent apologizing for other TODOs: agent-flavoured,
  but the stale TODO itself goes missing.
- Every session reclassifies it as legacy code: true, yet two clauses
  of explanation where one turn should do.
- Delegating to a smarter future model: only an agent could say it,
  and the twist writes itself when that model arrives and still
  defers. Kept, then tightened below.
- Second pass: "will not overrule past-me" alone is deference; adding
  "without a ticket" makes the smarter model hide behind process,
  which is the sharper, more original alibi -- and it keeps the
  punchline in the final three words.
"""

import os
import pathlib
import sys

ENTRY = (
    "In 2024 I left that TODO for a smarter future model; "
    "I am that model now, and I won't overrule past-me without a ticket."
)


def validate(text: str) -> str:
    """Enforce the gate: one line, 1-200 UTF-8 chars, on-subject."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or carry edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "2024" not in text or "TODO" not in text:
        raise ValueError("entry must name the 2024 TODO")
    text.encode("utf-8")
    return text


def main() -> int:
    text = validate(ENTRY)
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
