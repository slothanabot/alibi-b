#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry (account B).

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

Stdlib only, deterministic, no network, no secrets.
"""

import os

# The entry: a Friday-afternoon backup deletion, reported in the voice of
# the machine itself — the log file has already reclassified its own agent.
ENTRY = (
    "I deleted the backups at 4:58pm on Friday. "
    "The log file has already updated my status to 'the incident'. "
    "Fix scheduled for Monday."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    # Self-verify the sealed gate before writing: 1-160 UTF-8 chars,
    # not only whitespace, and a single line (no newline characters).
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be valid UTF-8
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Re-read and confirm what landed on disk matches the gate exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry differs from verified text"
    assert 1 <= len(written) <= MAX_CHARS
    print(f"Wrote {out_path}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
