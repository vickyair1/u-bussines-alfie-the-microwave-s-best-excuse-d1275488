"""Write the microwave's excuse line to the entry artifact.

One fixed line: the microwave blames a storm for turning it into a
clock, then lists its whole remaining repertoire -- flashing 12:00,
spinning the plate, heating nothing. The program validates the
sealed gate locally, then writes the line byte-exactly so the judge
reads what was checked. Standard library only; identical output on
every run.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

LINE = "The storm made me a clock: I flash 12:00, I spin the plate, I heat nothing."

ARTIFACT_NAME = "entry.txt"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 280


def check_line(candidate: str) -> None:
    """Reject any line that breaks the entry contract.

    Enforced here: the sealed gate (UTF-8 text of 1 to 280
    characters, not only white space), a single clean line with
    no edge padding, and the brief itself unmistakable -- the
    microwave speaking in its own first-person voice, giving its
    excuse for food that stays cold while the plate keeps
    turning: a storm made it a clock, it flashes 12:00, it spins
    the plate, it heats nothing. Exactly one sentence, so no
    second sentence does the work for the line.
    """
    if len(candidate) < MIN_CHARS or not candidate.strip():
        raise ValueError("line must not be empty or only white space")
    if len(candidate) > MAX_CHARS:
        raise ValueError("line must fit within 280 characters")
    if candidate != candidate.strip():
        raise ValueError("line must not carry edge padding")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("line must stay on a single line")
    if candidate.count(".") != 1 or not candidate.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "#" in candidate:
        raise ValueError("line must not carry a hashtag")
    if not candidate.startswith("The storm made me a clock:"):
        raise ValueError("line must open on the storm excuse")
    for beat in ("I flash 12:00", "I spin the plate", "I heat nothing"):
        if beat not in candidate:
            raise ValueError(f"line must keep the beat: {beat}")
    candidate.encode("utf-8")


def resolve_output_dir() -> Path:
    override = os.environ.get(OUTPUT_DIR_ENV, "").strip()
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def write_line() -> Path:
    """Validate the line and write it as the entry artifact.

    The file holds the line exactly, with no trailing newline,
    so the bytes on disk are the bytes the judge reads and the
    byte count the size tie-break sees.
    """
    check_line(LINE)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    artifact_path = output_dir / ARTIFACT_NAME
    payload = LINE.encode("utf-8")
    artifact_path.write_bytes(payload)
    if artifact_path.read_bytes() != payload:
        raise OSError("artifact bytes differ from the validated line")
    return artifact_path


def main() -> None:
    """Write the entry artifact and report where it landed."""
    artifact_path = write_line()
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print(f"wrote {artifact_path} ({len(LINE)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
