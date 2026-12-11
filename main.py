"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The line is at most 200 characters, per the bounty gate.
"""

import os
from pathlib import Path

LINE = "By December 2027, AI agents will execute more Bitcoin transactions than human traders, yet the median agent-managed wallet will hold under $100, because agents move money rather than keep it."

if not 1 <= len(LINE) <= 200:
    raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
