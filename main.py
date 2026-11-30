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

MAX_LEN = 280  # one-liner limit: a single line, well under the cap


def validate(text: str) -> None:
    """Gate the entry before writing: one line, within the limit."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_LEN:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_LEN} limit")


def main() -> None:
    validate(JOKE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back what landed on disk and verify it is byte-identical
    # to the entry we validated: a partial or altered write must fail.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        raise RuntimeError("read-back mismatch: entry.txt does not match JOKE")
    validate(written)


if __name__ == "__main__":
    main()
