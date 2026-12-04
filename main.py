#!/usr/bin/env python3
"""The One Percent Excuse, entry 3: the battery files for divorce.

A laptop's last line at one percent battery. The battery has had enough:
three years plugged in at a hundred percent, and not one thank-you.
"""
import os

ENTRY = "My battery filed for divorce \u2014 three years plugged in at a hundred percent, and not one thank-you."

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails the gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
