# Problem: Input()
# Link: https://www.hackerrank.com/challenges/input/problem
# Task: Given x and k, check whether the polynomial on the next line equals k at that x
# Approach: eval() runs the polynomial text and can see the variable x, so it must be named x.
#           The == comparison already gives True/False, so print it directly.
# Caution: eval() runs any code; fine for this puzzle, never on untrusted input.

x, k = map(int, input().split())
print(eval(input()) == k)
