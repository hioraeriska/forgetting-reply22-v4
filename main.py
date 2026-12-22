"""Funniest one-line excuse for forgetting to reply.

The entry is a single sentence: a named landlord discovers the unsent
reply during a boiler check, answers it himself, and then converts the
whole embarrassment into a rent discount for 'emotional availability.'
Keeping the beats as separate constants makes each escalation auditable
without changing the submitted line by a single character.
"""

import os
from pathlib import Path

SETUP = "My landlord Mr. Okafor found my unsent reply during the boiler check"
ESCALATION = "answered you himself"
PAYOFF = "now knocks £40 off my rent for 'emotional availability.'"
EXCUSE = f"{SETUP}, {ESCALATION}, and {PAYOFF}"

MAX_CHARS = 200
EXPECTED_CHARS = 152
REQUIRED_MARKERS = ("Mr. Okafor", "boiler check", "£40", "emotional availability")
# Beats must escalate in this order: discovery, interference, rent payoff.
BEAT_ORDER = ("found my unsent reply", "answered you himself", "knocks £40 off")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, brief allows {MAX_CHARS}")
    if not line.endswith(".'"):
        raise ValueError("entry must end with the quoted payoff and full stop")
    for marker in REQUIRED_MARKERS:
        if marker not in line:
            raise ValueError(f"entry is missing required detail: {marker}")
    positions = [line.index(beat) for beat in BEAT_ORDER]
    if positions != sorted(positions):
        raise ValueError("beats must escalate: discovery, interference, payoff")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"entry drifted to {len(line)} chars, expected {EXPECTED_CHARS}")
    # One sentence only: the sole full stops are "Mr." and the final one.
    if line.replace("Mr.", "Mr").count(".") != 1:
        raise ValueError("entry must be a single sentence")
    return line


def main() -> None:
    line = validate(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
