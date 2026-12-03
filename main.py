#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - one-liner entry.
Writes the single line (<=199 chars) to /output/entry.txt."""
import os

LINE = "SPF 10000: one coat and you're not a creature of the night anymore, you're just a guy at the beach who happens to be immortal. Finally, a sunrise that doesn't kill you."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
