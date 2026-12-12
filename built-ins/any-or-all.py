# Problem: Any or All
# Link: https://www.hackerrank.com/challenges/any-or-all/problem
# Task: Print True if ALL integers are positive AND ANY of them is a palindrome
# Approach: all(...) = every item true, any(...) = at least one true (both short-circuit).
#           Keep the numbers as strings so the palindrome check is x == x[::-1]; use int(x) for the sign check.

n = input()
nums = input().split()
print(all(int(x) > 0 for x in nums) and any(x == x[::-1] for x in nums))
