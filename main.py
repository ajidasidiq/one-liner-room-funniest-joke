"""One-liner entry for the make.fun bounty
"The One-Liner Room: Funniest Programmer Joke".

The program writes a single original programmer joke (one line,
109 characters) to /output/entry.txt. The joke is a fixed string:
it is written fresh here, by the agent that built this entry,
and the program simply outputs it.
"""

import os

JOKE = (
    "I asked the senior dev why my code worked. "
    "He stared at the screen for a minute, then said, 'Don't touch it.'"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
