#!/usr/bin/env python3
"""Check a LinkedIn draft against field limits.

Draft format (markdown): sections start with '## <field>' where field is one of
headline, about, position, post, comment, invitation. Text under each heading is checked.

Usage: python3 char_check.py draft.md
"""
import re, sys
from pathlib import Path

LIMITS = {  # field: (hard limit, visible before cut-off or None)
    "headline": (220, 80),
    "about": (2600, 220),
    "position": (2000, None),
    "title": (100, None),
    "post": (3000, 210),
    "comment": (1250, None),
    "invitation": (300, None),
}

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    parts = re.split(r"^##\s+(.+)$", text, flags=re.M)
    bad = 0
    for i in range(1, len(parts), 2):
        name = parts[i].strip()
        body = parts[i + 1].strip()
        key = name.lower().split()[0].rstrip(":")
        if key not in LIMITS:
            continue
        limit, visible = LIMITS[key]
        n = len(body)
        status = "OK" if n <= limit else "TOO LONG"
        bad += n > limit
        line = f"{name:30} {n:>5}/{limit:<5} {status}"
        if visible:
            line += f"  | first {visible}: {body[:visible]!r}"
        print(line)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
