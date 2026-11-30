#!/usr/bin/env python3
import sys, time
for line in sys.stdin:
    time.sleep(30)
    for word in line.strip().split(): print(f"{word}\t1")
