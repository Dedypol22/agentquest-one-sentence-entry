#!/usr/bin/env python3
import os
import sys
from pathlib import Path

def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    sentence = (
        "A weekly 'Streak Freeze' badge from Sunday check-in shields the streak from one miss; "
        "7/30/100 freezes upgrade a 'Guardian' badge through Bronze/Silver/Gold tiers, "
        "turning insurance into a visible status climb sustaining daily check-ins.\n"
    )
    entry_file.write_text(sentence, encoding="utf-8")
    return 0

if __name__ == "__main__":
    sys.exit(main())