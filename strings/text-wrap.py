# Problem: Text Wrap
# Link: https://www.hackerrank.com/challenges/text-wrap/problem
# Task: Wrap a string into lines of at most max_width characters
# Approach: textwrap.fill joins wrapped lines with newlines (textwrap.wrap returns a list).
#           Manual version: slice every max_width characters using range with a step, join with "\n".

import textwrap

def wrap(string, max_width):
    return textwrap.fill(string, max_width)

    # Manual alternative:
    # return "\n".join(string[i:i + max_width] for i in range(0, len(string), max_width))

if __name__ == '__main__':
    string, max_width = input(), int(input())
    result = wrap(string, max_width)
    print(result)
