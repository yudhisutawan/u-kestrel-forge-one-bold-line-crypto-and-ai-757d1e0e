"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt.
Stdlib only. Deterministic: the same line on every run.

The line is the winner of a pairwise tournament over 14 candidates
(8 from Hermes, 6 local) judged on the competition's own criteria.
It won because it pairs a single checkable number (Bitcoin at $1M)
with a novel mechanism (AI agents holding BTC as their reserve asset):
bold enough to surprise, specific enough to verify in 2027.
"""

import os

LINE = (
    "In 2027, Bitcoin will pass $1 million \u2014 not because humans bought it, "
    "but because AI agents will hold BTC as their default reserve asset."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# Gate check: LINE is 137 characters (139 bytes UTF-8), inside the 1-200
# character gate. No trailing newline is written, so entry.txt holds
# exactly one line and nothing else.
