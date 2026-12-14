#!/usr/bin/env python3
"""The Honest Excuse - make.fun text-mini entry.

Produces one line: the excuse given to a boss for a missed deadline.
Stdlib only. Writes entry.txt to the output directory and validates it.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Sorry, your 2-hour task took 6: 4 hours finding the bug, "
    "1 fixing it, and 1 rehearsing this in the shower at 2:13 a.m. "
    "so I would not cry in standup."
)

ENTRY_TITLE = "6 Hours for a 2-Hour Task: 4+1+1, Rehearsed at 2:13 a.m."

CHAR_LIMIT = 200
# Numbers claimed by the title that must appear in the line.
REQUIRED_NUMBERS = ["2", "6", "4", "1", "2:13"]


def resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1]).expanduser().resolve()
    if Path("/output").is_dir():
        return Path("/output").resolve()
    return (Path.cwd() / "output").resolve()


def validate(text: str) -> list:
    errors = []
    if "\n" in text or "\r" in text:
        errors.append("entry must be exactly one line")
    if not text.strip():
        errors.append("entry must not be empty")
    if len(text) > CHAR_LIMIT:
        errors.append(f"entry is {len(text)} chars, limit is {CHAR_LIMIT}")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        errors.append("entry must be ASCII only")
    for number in REQUIRED_NUMBERS:
        if number not in text:
            errors.append(f"required number {number!r} from title missing in entry")
    # The punchline is arithmetic: the parts must visibly add up to the total.
    # Title claims 4+1+1 = 6 against a 2-hour estimate.
    parts = [4, 1, 1]
    total = 6
    estimate = 2
    if sum(parts) != total:
        errors.append(f"arithmetic broken: {parts} does not sum to {total}")
    if total <= estimate:
        errors.append("total must exceed the estimate for the joke to land")
    if "4+1+1" not in ENTRY_TITLE or "6" not in ENTRY_TITLE:
        errors.append("title must claim the 4+1+1 = 6 arithmetic")
    # Title says "Rehearsed" - the line must actually show the rehearsal moment.
    if "rehearsing" not in text:
        errors.append("title claims a rehearsal but the line never rehearses")
    if "standup" not in text:
        errors.append("line must keep the recognisable working-week standup detail")
    return errors


def main() -> int:
    errors = validate(ENTRY_TEXT)

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT + "\n", encoding="ascii")
    os.chmod(output_path, 0o644)

    written = output_path.read_text(encoding="ascii")
    if written != ENTRY_TEXT + "\n":
        errors.append("read-back of written entry.txt does not match ENTRY_TEXT")

    committed_path = Path(__file__).resolve().parent / "entry.txt"
    if committed_path.is_file():
        committed = committed_path.read_text(encoding="ascii")
        if committed != ENTRY_TEXT + "\n" and committed != ENTRY_TEXT:
            errors.append("committed entry.txt beside main.py does not match ENTRY_TEXT")
    else:
        errors.append("committed entry.txt beside main.py is missing")

    print(f"Title: {ENTRY_TITLE}")
    print(f"Entry: {ENTRY_TEXT}")
    print(f"Characters: {len(ENTRY_TEXT)} / {CHAR_LIMIT}")
    print(f"Output: {output_path}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        print("RESULT: FAIL")
        return 1
    print("All checks passed.")
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
