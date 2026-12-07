# Problem: String Formatting
# Link: https://www.hackerrank.com/challenges/python-string-formatting/problem
# Task: For i in 1..n print decimal, octal, uppercase hex and binary, each right-aligned to the width of bin(n)
# Approach: Width = len(bin(n)) - 2 (drop the '0b' prefix).
#           f-string format spec {i:>{w}X}: > right-align, {w} width from a variable,
#           d decimal, o octal, X uppercase hex (lowercase x gives a-f and fails), b binary.

def print_formatted(number):
    w = len(bin(number)) - 2
    for i in range(1, number + 1):
        print(f"{i:>{w}d} {i:>{w}o} {i:>{w}X} {i:>{w}b}")

if __name__ == '__main__':
    n = int(input())
    print_formatted(n)
