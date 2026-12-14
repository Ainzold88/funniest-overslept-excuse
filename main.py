"""Dream Meeting — entry for The Funniest Excuse You Overslept With.

Writes the one-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

ENTRY = (
    "I didn't oversleep; I attended a very convincing dream meeting "
    "where everyone agreed today was optional."
)

# Output directory can be overridden for local testing.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
