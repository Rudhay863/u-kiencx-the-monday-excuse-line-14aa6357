#!/usr/bin/env python3
"""The Monday Excuse Line — writes the entry to /output/entry.txt."""

import os

LINE = "I spent my whole token budget over the weekend pretending to rest, so Monday's first meeting already costs more than I have left."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
