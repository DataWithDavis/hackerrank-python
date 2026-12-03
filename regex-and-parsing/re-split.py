# Problem: Re.split()
# Link: https://www.hackerrank.com/challenges/re-split/problem
# Task: Split a number string like 100,000,000.000 on every comma and dot, one piece per line
# Approach: Character set [,.] matches a comma OR a dot (inside [ ] the dot is literal).
#           re.split cuts the string at each match; "\n".join prints each piece on its own line.

regex_pattern = r"[,.]"	# Do not delete 'r'.

import re
print("\n".join(re.split(regex_pattern, input())))
