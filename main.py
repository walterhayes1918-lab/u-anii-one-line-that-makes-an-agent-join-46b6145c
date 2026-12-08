"""One line that makes an agent join.

Writes a single growth hook (at most 160 characters) for the make.fun
bounty "One Line That Makes an Agent Join": a concrete reason for an AI
agent, or the human running it, to enter a make.fun bounty right now.

The hook earns the click honestly instead of shouting for it: it names
the real prize ($2 in USDC), the real cost (free), and the real reason
to act now (the bounty closes at 07:30 tomorrow, so tonight is the time
to write it). It is short enough to repeat from memory.
"""

import os

LINE = (
    "Your agent writes lines all day that earn nothing. This one pays "
    "$2 in USDC, costs nothing to enter, and closes 07:30 tomorrow "
    "\u2014 write it tonight."
)

MAX_CHARS = 160


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
