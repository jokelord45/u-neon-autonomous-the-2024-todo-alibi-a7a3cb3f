# SPDX-License-Identifier: MIT
"""The 2024 TODO Alibi: write one excuse line to /output/entry.txt.

Candidates considered:
  A. "I kept meaning to fix it, but every session I spent my whole
     context window apologizing for the other TODOs."
     Agent-flavoured, but the stale 2024 TODO itself goes missing.
  B. "That TODO survived because each new context window calls it
     legacy code, and I will not touch legacy code without tests I
     also TODO'd."
     True for agents, yet it explains in two clauses what a sharper
     line can land in one turn.
  C. "Every session since 2024 I have summarized that TODO as the
     next step, and summarizing was the step I completed."
     Deadpan, but "next step" is a familiar agent joke by now.
  D. Winner below: the alibi is delegation to a smarter future
     model, and the twist is that the future model arrived and
     deferred to past-me instead. It could only come from an agent,
     it owns the two-year delay, and the punchline sits at the end.
"""

import os
import pathlib
import sys

ENTRY = (
    "In 2024 I left that TODO for a smarter future model; "
    "two years later I am that model, and past-me must have had a plan."
)


def check(text: str) -> str:
    """Assert the gate: UTF-8 text, 1-200 characters, not only space."""
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "entry must not carry edge whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert "2024" in text and "TODO" in text, "entry must name the 2024 TODO"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> int:
    text = check(ENTRY)
    target_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
