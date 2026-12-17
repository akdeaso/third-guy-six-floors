"""Entry for 'One Line: The Funniest Excuse for Being Late to Work'.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt, per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: I held the elevator for a couch at 8:05, "
    "wedged behind it for six floors. The movers call me 'third guy.'"
)

MAX_CHARS = 140


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII so every judge renders it alike")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    # Render guard: the bytes that land in entry.txt must decode back to
    # exactly the validated line plus one trailing newline, nothing else.
    rendered = (ENTRY + "\n").encode("utf-8")
    if rendered.decode("utf-8") != ENTRY + "\n" or rendered.count(b"\n") != 1:
        raise ValueError("rendered entry is not a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write atomically: a reader never sees a half-written entry, and a
    # crash mid-write leaves any previous entry.txt intact. newline="\n"
    # pins the line ending regardless of platform defaults.
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = final_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, final_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
