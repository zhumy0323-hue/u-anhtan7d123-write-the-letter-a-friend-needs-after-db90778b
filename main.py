"""Entry generator: writes the competition entry to entry.txt."""

import os

# The entry is a letter to a friend after a crypto mistake: comfort first,
# then the one rule (never invest rent money, never decide while panicking).
ENTRY = """Hey. I know that sick feeling: staring at the screen, doing the maths again like the numbers might change. Mine was a coin I bought at 2am because a stranger online sounded sure. It didn't.

Here's the one thing I wish someone had told me then: never put in money you'd miss at rent time, and never decide anything while your heart is still racing. Wait a day. The market will still be there.

You haven't ruined anything. You've just paid for a lesson most of us pay for. I'm here. Next time, text me before you tap buy, yeah?"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
