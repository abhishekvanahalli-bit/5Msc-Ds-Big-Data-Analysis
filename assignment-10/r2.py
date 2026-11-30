#!/usr/bin/env python3
import sys
curr_p, curr_q = None, 0
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 2: continue
    p, q = parts[0], int(parts[1])
    if p == curr_p: curr_q += q
    else:
        if curr_p is not None: print(f"{curr_p}\t{curr_q}")
        curr_p, curr_q = p, q
if curr_p is not None: print(f"{curr_p}\t{curr_q}")
