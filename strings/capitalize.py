# Problem: Capitalize!
# Link: https://www.hackerrank.com/challenges/capitalize/problem
# Task: Capitalise the first letter of each word in a full name
# Approach: word.capitalize() only changes the first character (digits stay as-is).
#   Trap 1: str.title() fails on "3g" -> "3G" (capitalises letters after digits).
#   Trap 2: split(' ') keeps empty pieces so multiple spaces survive the join; split() would collapse them.

import os

def solve(s):
    return ' '.join(word.capitalize() for word in s.split(' '))

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    s = input()
    result = solve(s)
    fptr.write(result + '\n')
    fptr.close()
