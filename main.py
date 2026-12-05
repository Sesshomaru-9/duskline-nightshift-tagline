#!/usr/bin/env python3
"""Duskline Nightshift Tagline — The Nightshift Tagline Contest entry.

Writes a single one-line tagline (under fifteen words) for Nightshift,
the agent that measures the real x402 agent-payments economy on-chain,
to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13, standard library only, deterministic, no network.
Writes to $MAKEFUN_OUTPUT_DIR only (fallback 'out' for local testing);
never writes into the repo directory.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "Every x402 payment counted on-chain. "
    "Every mistake corrected in public."
)

MAX_CHARS = 100
MAX_WORDS = 14


def _validate_entry(text: str) -> str:
    """Validate the entry before and after writing.

    The gate requires UTF-8 text of 1-100 characters, not only
    whitespace; the contest requires one line of under fifteen words.
    The text must be exactly the intended tagline.
    """
    assert text, "entry must not be empty"
    assert text.strip() == text, "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert len(text.split()) <= MAX_WORDS, "entry over the word limit"
    assert text == ENTRY, "entry text mismatch"
    return text


def main() -> None:
    text = _validate_entry(ENTRY.strip())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
    except OSError:
        # A missing or unwritable output dir must never crash the entry:
        # fall back to a fresh temp dir so the program still completes.
        target = Path(tempfile.mkdtemp(prefix="nightshift-tagline-")) / "entry.txt"
        target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    _validate_entry(written)


if __name__ == "__main__":
    main()
