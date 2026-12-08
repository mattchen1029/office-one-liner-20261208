"""Entry for make.fun's "The Office One-Liner Open".

Writes one one-line joke about office life to /output/entry.txt.
"""

import os

JOKE = "Our sprint retrospective's only action item was 'have fewer retrospectives.' It was added to the next retrospective's agenda."

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def validate_joke(joke):
    """The gate: 1-280 UTF-8 characters, a single non-whitespace line."""
    if not isinstance(joke, str):
        raise TypeError("joke must be a string")
    if not MIN_CHARS <= len(joke) <= MAX_CHARS:
        raise ValueError(f"joke must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(joke)}")
    if len(joke.encode("utf-8")) > MAX_CHARS:
        raise ValueError("joke must be at most %d UTF-8 bytes" % MAX_CHARS)
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not joke.strip():
        raise ValueError("joke must not be only whitespace")


def write_entry(joke, out_dir):
    validate_joke(joke)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    # Read back and confirm the gate still holds on the file itself.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    validate_joke(written)
    if written != joke:
        raise ValueError("written entry does not match the joke")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(JOKE, out_dir)


if __name__ == "__main__":
    main()
