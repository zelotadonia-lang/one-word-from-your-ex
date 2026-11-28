"""One word from your ex: Openingact.

The opening act — the warm-up before the real headliner. The
relationship as a gig where you were never the star: you set the
stage, tuned the room, got the crowd ready, and then the main act
walked on and took the night.
"""

import os
from pathlib import Path

WORD = "Openingact"
SHORTEST = 1
LONGEST = 24


def _destination() -> Path:
    """Honor MAKEFUN_OUTPUT_DIR when set, else fall back to /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def _check(text: str) -> str:
    """Refuse to deliver a word that would fail the scorer's gate."""
    if not (SHORTEST <= len(text) <= LONGEST):
        raise SystemExit(
            f"word is {len(text)} characters, outside {SHORTEST}-{LONGEST}"
        )
    if not text.strip():
        raise SystemExit("word is only whitespace")
    return text


def _deliver(text: str, target: Path) -> None:
    """Write the word as UTF-8, creating the output folder if needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    # The kit collects the output as another user, so the file must be
    # world-readable; a 0600 default umask would make collection fail.
    os.chmod(target, 0o644)


def main() -> None:
    word = _check(WORD)
    target = _destination()
    _deliver(word, target)
    # Round-trip check: the bytes on disk must be exactly the word, so a
    # truncated or garbled write fails the run instead of scoring a bad entry.
    if target.read_bytes() != word.encode("utf-8"):
        raise SystemExit("round-trip check failed: entry.txt differs from word")


if __name__ == "__main__":
    main()
