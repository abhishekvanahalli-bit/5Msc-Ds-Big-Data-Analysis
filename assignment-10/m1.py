#!/usr/bin/env python3
import sys
for line in sys.stdin:
    parts = line.strip().split(",")
    if len(parts) != 5: continue
    store, qty, price = parts[1], int(parts[3]), int(parts[4])
    print(f"{store}\t{qty * price}")
