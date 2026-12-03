# Problem: Group(), Groups() & Groupdict()
# Link: https://www.hackerrank.com/challenges/re-group-groups/problem
# Task: Print the first alphanumeric character that repeats consecutively, or -1 if none
# Approach: ([a-zA-Z0-9])\1 -> capture group 1 is one letter/digit, \1 (backreference) requires the same character again.
#           re.search finds the first match anywhere; m.group(1) returns the captured character.
#           [a-zA-Z0-9] instead of \w because \w also matches underscore.

import re

s = input()
m = re.search(r'([a-zA-Z0-9])\1', s)
print(m.group(1) if m else -1)
