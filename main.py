#!/usr/bin/env python3
"""Write the robots-moved-in one-liner to entry.txt."""
import os
import sys
JOKE = "My coffee machine only brews decaf after 2 p.m., logged my third cup as 'a cry for help,' and forwarded the report to my dentist, who replied before I did."

def main():
    data = JOKE.encode("utf-8")
    # Gate: the entry must be 1-240 characters of UTF-8 text, no control characters.
    if not 1 <= len(JOKE) <= 240 or any(b < 32 for b in data):
        sys.exit("joke failed the length/control-character check")
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    if open(path, "rb").read() != data:
        sys.exit("entry.txt on disk does not match the joke")
    print(f"entry.txt ready: {len(data)} bytes at {path}")

main()
