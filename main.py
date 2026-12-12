#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Your Wi-Fi Router's Brutally Honest One-Line Apology" ($2.50, https://make.fun/bounty/u-bryanphan-your-wi-fi-router-s-brutally-honest-one-cd81f27d), by @piratedyan-02.
Gate: at most 160 characters, one sentence, English, plain text, no hashtags or emojis. 123 characters, the router confesses it panics exactly when the call or deploy matters most.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Sorry I dropped your call - I saw your boss's face freeze and panicked, which is also why I only ever do it during deploys."

def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
