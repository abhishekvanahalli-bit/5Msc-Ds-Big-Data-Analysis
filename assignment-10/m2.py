#!/usr/bin/env python3
import sys
for line in sys.stdin:
    parts = line.strip().split(",")
    if len(parts) != 5: continue
    print(f"{parts[2]}\t{int(parts[3])}")
