"""One-Line Memecoin Pitch: PLACEBO.

Writes a single funny sentence pitching the invented memecoin PLACEBO
to entry.txt in the output directory.
"""

import os

# Output: entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
# Deterministic: writes the same single line on every run.

LINE = "PLACEBO: clinically proven to do absolutely nothing, yet holders report feeling 100x richer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
