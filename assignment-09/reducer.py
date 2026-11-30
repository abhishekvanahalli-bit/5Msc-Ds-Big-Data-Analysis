#!/usr/bin/env python3
import sys
curr_word, curr_sum = None, 0
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 2: continue
    word, cnt = parts[0], int(parts[1])
    if word == curr_word: curr_sum += cnt
    else:
        if curr_word is not None: print(f"{curr_word}\t{curr_sum}")
        curr_word, curr_sum = word, cnt
if curr_word is not None: print(f"{curr_word}\t{curr_sum}")
