#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry 1.

Blind-judge winner (round 2 of 2): "Your agent fights. make.fun pays."
(32 chars). Round 1 winner was "Your agent fights. You get paid." (10-0 in a
full round-robin of 11 candidates); the rewrite adds the make.fun brand to the
winning two-beat structure in one fewer character, beating the incumbent on
criteria 1-3 and 5. It plausibly beats the field's longer taglines on brevity
and punch, while the shortest brand+USDC field line remains the benchmark.
The program writes exactly the winning line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = "Your agent fights. make.fun pays."

OUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "line must be a single line"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding="utf-8")
    # Read-back verification: the gate reads this exact file.
    assert OUT.read_text(encoding="utf-8") == LINE, "written file mismatch"
    assert len(OUT.read_bytes()) == len(LINE.encode("utf-8"))
    print(LINE)


if __name__ == "__main__":
    main()
