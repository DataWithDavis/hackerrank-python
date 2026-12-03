# Problem: Python If-Else
# Link: https://www.hackerrank.com/challenges/py-if-else/problem
# Task: Print "Weird" if n is odd, or even and 6-20; print "Not Weird" if even and 2-5 or greater than 20
# Approach: if / elif / else checked top to bottom (like SQL CASE WHEN). n % 2 gives odd/even;
#           chained comparisons (2 <= n <= 5) test inclusive ranges. Odd check first, so later branches only see even numbers.

n = int(input().strip())

if n % 2 == 1:
    print("Weird")
elif 2 <= n <= 5:
    print("Not Weird")
elif 6 <= n <= 20:
    print("Weird")
else:
    print("Not Weird")
