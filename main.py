#!/usr/bin/env python3
import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
entry_path = os.path.join(OUTPUT_DIR, "entry.txt")

line = "Sunlight isn't your enemy — it's the invitation you've waited four centuries to accept. SPF 1000: your first sunrise, zero ash, infinite bragging rights."

with open(entry_path, "w", encoding="utf-8") as f:
    f.write(line)

print(line)
sys.exit(0)