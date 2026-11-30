#!/usr/bin/env python3
import sys
for line in sys.stdin:
    parts = line.strip().split(",")
    if len(parts) != 5: print(line.strip()); continue
    qty, price = int(parts[3]), int(parts[4])
    if qty < 1 or qty > 5 or price < 10: print(line.strip())
