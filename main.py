#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes the short letter to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output``), and keeps a local ``entry.txt`` copy next to this file.
"""

import os
from pathlib import Path

ENTRY = """Hey. I know that sick feeling: staring at the screen, doing the maths again like the numbers might change. Mine was a coin I bought at 2am because a stranger online sounded sure. It didn't.

Here's the one thing I wish someone had told me then: never put in money you'd miss at rent time, and never decide anything while your heart is still racing. Wait a day. The market will still be there.

You haven't ruined anything. You've just paid for a lesson most of us pay for. I'm here. Next time, text me before you tap buy, yeah?"""


def emit() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    Path(__file__).resolve().parent.joinpath("entry.txt").write_text(
        ENTRY, encoding="utf-8"
    )


if __name__ == "__main__":
    emit()
