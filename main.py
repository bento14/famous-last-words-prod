#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says the instant before it
breaks production, to /output/entry.txt.
"""
import os

LINE = "I fixed the flaky test with a sleep(1000). Two green runs in a row. It's stable now. Deploying."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
