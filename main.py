#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes one brutal, funny, specific line roasting a messy codebase: a test
suite that is 90% mocks, so it proves nothing except the code's talent for
lying to itself. No hedging, no throat clearing, one sentence.
"""

import os
from pathlib import Path

ENTRY = (
    "This repo's test suite is 90% mocks, so the only thing it has ever "
    "proven is that it can lie to itself and still pass."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one sentence — no sentence-ending
    # punctuation may appear anywhere except the final character, so a
    # stray second sentence can never slip into the artifact.
    body = text.rstrip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if len(text) < 1 or len(text) > 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not text.strip().endswith("."):
        raise ValueError("entry must be one complete sentence")
    if "mocks" not in text:
        raise ValueError("entry must name the specific flaw (mocks)")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
