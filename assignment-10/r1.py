#!/usr/bin/env python3
import sys
curr_s, curr_rev = None, 0
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 2: continue
    s, val = parts[0], int(parts[1])
    if s == curr_s: curr_rev += val
    else:
        if curr_s is not None: print(f"{curr_s}\t{curr_rev}")
        curr_s, curr_rev = s, val
if curr_s is not None: print(f"{curr_s}\t{curr_rev}")
