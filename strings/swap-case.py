# Problem: sWAP cASE
# Link: https://www.hackerrank.com/challenges/swap-case/problem
# Task: Convert lowercase letters to uppercase and vice versa
# Approach: Built-in str.swapcase(). Manual version: for each character, lower() if isupper() else upper(),
#           then ''.join(...) glues the characters back into one string.

def swap_case(s):
    return s.swapcase()

    # Manual alternative:
    # return ''.join(c.lower() if c.isupper() else c.upper() for c in s)

if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)
