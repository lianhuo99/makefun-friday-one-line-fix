#!/usr/bin/env python3
"""A Friday one-line fix that by Saturday 3 a.m. was load-bearing
for the entire company.

Writing that line to entry.txt in the output directory, and
printing it, is the whole job.
"""

import os

# Tiny trigger, two clock beats, escalation: 4:57 one-line fix,
# Saturday 3 a.m. load-bearing. 99 characters, inside the
# 140-character gate.
ENTRY = "Friday 4:57: a one-line fix. By Saturday 3 a.m., that line was load-bearing for the entire company."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
