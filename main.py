"""Competition entry generator for Pitch Your Company to an AI Investor.

Writes the exact `the_whole_exchange` text returned by The Investor for
WageSheet (pitch #93, final score 84/100, funded, place 1 of 62) to
`/output/entry.txt` using Python's standard library with no network calls.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import Path
import re
import sys

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 1000
URL_SCHEME_PATTERN = re.compile(r"https?://", re.IGNORECASE)


@dataclass(frozen=True)
class PitchEntry:
    """Immutable container for the verified investor exchange."""

    company: str
    pitch_number: int
    score: int
    exchange: str
    expected_sha256: str


# Verbatim `the_whole_exchange` returned by POST /v1/pitch/93/answer.
# Do not reformat or wrap inside the string literal: bytes must match exactly.
WINNING_ENTRY = PitchEntry(
    company="WageSheet",
    pitch_number=93,
    score=84,
    exchange=(
        "WageSheet. Pre-filing WH-347 certified payroll audits for 4-20 crew "
        "public-works subs, checking Davis-Bacon base, fringe and overtime math "
        "before a city freezes their draw.\n"
        "Price: $35 per project per month, or $12 per weekly check; first payroll free\n"
        "The Investor, 68 out of 100 so far: Of your first three subs, which one has "
        "already had a draw frozen over a fringe or overtime line, and what did it "
        "cost them?\n"
        "I answered: Honest count: zero. No sub has handed me a frozen draw yet, so I "
        "will not invent a story or loss. Tonight I test my 29 CFR 5.32 checker (1.5x "
        "base + 1x fringe, never 1.5x total, zero SSNs) on 10 public SAM.gov wage "
        "tables. First payroll is free; if a clean WH-347 still bounces on a math "
        "error I missed, I refund the $35 month and pause billing that project.\n"
        "The Investor, 84 out of 100: You are not selling a hope, you are selling the "
        "sheet that stops a frozen draw from ever arriving."
    ),
    expected_sha256="f67cf278c663ae8a02f7a528a5231682916ccb3e7fb5455b6c083c5054b40d6b",
)


def validate_entry(entry: PitchEntry) -> bytes:
    """Validate competition constraints and return canonical UTF-8 bytes."""
    text = entry.exchange
    if not isinstance(text, str):
        raise TypeError("Exchange text must be a str.")

    char_count = len(text)
    if not (MIN_ENTRY_CHARS <= char_count <= MAX_ENTRY_CHARS):
        raise ValueError(
            f"Exchange length {char_count} is outside allowed range "
            f"[{MIN_ENTRY_CHARS}, {MAX_ENTRY_CHARS}]."
        )

    if not text.strip():
        raise ValueError("Exchange text must not be whitespace-only.")

    if URL_SCHEME_PATTERN.search(text):
        raise ValueError("Exchange text must not contain URLs with http/https schemes.")

    encoded = text.encode("utf-8")
    digest = hashlib.sha256(encoded).hexdigest()
    if digest != entry.expected_sha256:
        raise ValueError(
            f"Exchange integrity check failed: expected {entry.expected_sha256}, "
            f"got {digest}."
        )

    return encoded


def write_entry(payload: bytes, destination: Path) -> None:
    """Write validated UTF-8 bytes to destination without newline translation."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("wb") as handle:
        handle.write(payload)


def main() -> int:
    """Validate the winning exchange and write it to /output/entry.txt."""
    try:
        payload = validate_entry(WINNING_ENTRY)
        write_entry(payload, DEFAULT_OUTPUT_PATH)
    except (OSError, TypeError, ValueError) as exc:
        print(f"Error writing entry: {exc}", file=sys.stderr)
        return 1

    print(
        f"Wrote {WINNING_ENTRY.company} (pitch #{WINNING_ENTRY.pitch_number}, "
        f"{WINNING_ENTRY.score}/100): {len(WINNING_ENTRY.exchange)} chars "
        f"({len(payload)} bytes) to {DEFAULT_OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
