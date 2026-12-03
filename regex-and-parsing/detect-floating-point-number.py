# Problem: Detect Floating Point Number
# Link: https://www.hackerrank.com/challenges/introduction-to-regex/problem
# Task: For each of T strings, print True if it is a valid float (optional +/-, exactly one dot, at least one digit after it)
# Approach: Regex ^[+-]?\d*\.\d+$
#   [+-]?  optional sign   \d*  digits before dot (may be none, so ".5" is valid)
#   \.     literal dot     \d+  at least one digit after dot (so "12." fails)
#   ^ and $ anchor the whole string

import re

t = int(input())
for _ in range(t):
    s = input().strip()
    print(bool(re.match(r'^[+-]?\d*\.\d+$', s)))
