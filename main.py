#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Writes one line to <output>/entry.txt: a refrigerator's 2 AM
complaint — barefoot owner whispering to its light bulb, the secret
cake hidden behind the spinach, and the cold punchline that it
keeps secrets because it keeps everything. Specific, petty and
in the appliance's own voice, inside the gate's 139 characters.

Deterministic, standard library only, no network. Outside the
grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Oh, it's you. 2 AM, barefoot, whispering to a light bulb. "
    "Your secret cake is behind the spinach. "
    "I keep secrets. I keep everything."
)


MAX_CHARS = 139  # the gate's limit for this bounty


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # /output is the grader's mount (root-owned, mode 0777): write
    # inside it, never chmod it - that raises EPERM as user 65534.
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
