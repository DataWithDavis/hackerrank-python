# Problem: String Validators
# Link: https://www.hackerrank.com/challenges/string-validators/problem
# Task: Print True/False for whether s contains ANY alphanumeric, alphabetical, digit, lowercase, uppercase character
# Approach: str.isdigit() etc. check ALL characters; the task asks for ANY, so test each character
#           and use any(...) (at least one True). all(...) is the counterpart.

if __name__ == '__main__':
    s = input()
    print(any(c.isalnum() for c in s))
    print(any(c.isalpha() for c in s))
    print(any(c.isdigit() for c in s))
    print(any(c.islower() for c in s))
    print(any(c.isupper() for c in s))
