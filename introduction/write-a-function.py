# Problem: Write a function
# Link: https://www.hackerrank.com/challenges/write-a-function/problem
# Task: Return True if year is a leap year, otherwise False
# Approach: Divisible by 400 -> leap; else divisible by 100 -> not leap; else divisible by 4 -> leap.
#           Check the most specific rule first (400 before 100 before 4).

def is_leap(year):
    leap = False

    if year % 400 == 0:
        leap = True
    elif year % 100 == 0:
        leap = False
    elif year % 4 == 0:
        leap = True

    return leap

    # One-line alternative:
    # return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

year = int(input())
print(is_leap(year))
