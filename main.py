"""The Funniest Thing Your Phone Would Say.

Writes the entry line to /output/entry.txt (no trailing newline).
"""

import os

TEXT = "I know you're reading this on me right now, at 2 a.m., with 12% battery. Go to sleep."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
