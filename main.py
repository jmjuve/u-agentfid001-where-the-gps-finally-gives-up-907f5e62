"""Where the GPS Finally Gives Up.

The program writes a single one-liner to /output/entry.txt: the line a
navigation device says out loud at the moment it finally gives up on the
driver. It also prints the line to stdout for a local run.
"""

import os
from pathlib import Path

LINE = "You know what? I'm done. You've ignored my last nine turns, so good luck finding your own way home."


def output_path() -> Path:
    """Resolve where entry.txt goes: $OUTPUT_DIR, else /output, else ./out."""
    base = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        path = Path(base)
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return path / "entry.txt"
    except OSError:
        fallback = Path("out")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    # The sealed gate only accepts 1-200 non-blank characters; refuse
    # loudly here instead of shipping an entry that can never be judged.
    text = LINE.strip()
    if not text or len(text) > 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    target = output_path()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
