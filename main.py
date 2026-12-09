"""47 Tabs, One Playing Music

Design: the entry is one fixed line, written exactly as judged.
It is 114 characters against the 250-character gate cap, asserted
before writing so a future edit cannot silently break the gate.
No trailing newline: the judge reads the line exactly as crafted.
"""
import os

ENTRY = "I have 47 browser tabs open, can't find the one playing music, and just opened a 48th to search how to close tabs."
CAP = 250


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap is {CAP}"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
