#!/usr/bin/env python3
import sys
for line in sys.stdin:
    sys.stderr.write("reporter:status:processing line\n")
    sys.stderr.write("reporter:counter:MyGroup,Lines,1\n")
    for word in line.strip().split(): print(f"{word}\t1")
