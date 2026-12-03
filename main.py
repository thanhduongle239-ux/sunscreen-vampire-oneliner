#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - one-liner entry for make.fun.

The line sells SPF 10000 sunscreen to a vampire by flipping the
vampire's curse into a benefit: one coat turns "creature of the night"
into "a guy at the beach who happens to be immortal". The joke lands
because the vampire's real problem is not burning, it is missing out
on daylight life; the sunscreen gives that life back.

Writes the single line (168 characters, under the 199 limit) to
/output/entry.txt, where the judge reads it.
"""
import os

LINE = "SPF 10000: one coat and you're not a creature of the night anymore, you're just a guy at the beach who happens to be immortal. Finally, a sunrise that doesn't kill you."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
