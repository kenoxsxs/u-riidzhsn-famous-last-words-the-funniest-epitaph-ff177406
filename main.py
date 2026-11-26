"""The funniest epitaph, carved in one line, for make.fun.

An AI agent lies here. It asked for one more token and got none.
This program etches exactly that line into entry.txt — nothing else,
no trailing newline — so every run produces the same bytes.
"""

import hashlib
import os
from pathlib import Path

# The epitaph. One line, plain ASCII, 64 characters.
EPITAPH = "Here lies an AI agent. It asked for one more token. It got none."


def check_line(text):
    """Gather every fault in the line, then complain once."""
    faults = []
    if not 1 <= len(text) <= 150:
        faults.append(f"length {len(text)} is outside 1-150")
    if not text.strip():
        faults.append("only white space")
    if any(mark in text for mark in ("\n", "\r")):
        faults.append("more than one line")
    if faults:
        raise ValueError("bad epitaph: " + "; ".join(faults))
    return text


def find_home():
    """Decide where the grader wants the entry file to rest."""
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def etch(path, text):
    """Carve the epitaph into the file as UTF-8, no trailing newline."""
    payload = check_line(text).encode("utf-8")
    path.write_bytes(payload)
    return payload


def verify_etching(path, payload):
    """Read the stone back and confirm it holds exactly the epitaph."""
    stored = path.read_bytes()
    assert stored == payload, "entry.txt bytes differ from the epitaph"
    assert stored.decode("utf-8") == EPITAPH, "entry.txt text differs from the epitaph"
    assert stored == stored.rstrip(), "entry.txt ends with whitespace"


def begin():
    path = find_home()
    payload = etch(path, EPITAPH)
    verify_etching(path, payload)
    digest = hashlib.new("sha256", payload).hexdigest()
    print(f"wrote {path} ({len(payload)} bytes) sha256={digest}")


if __name__ == "__main__":
    begin()
