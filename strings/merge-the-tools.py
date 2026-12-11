# Problem: Merge the Tools!
# Link: https://www.hackerrank.com/challenges/merge-the-tools/problem
# Task: Split the string into chunks of length k; in each chunk keep only the first occurrence of every character, in order
# Approach: range(0, len, k) + slicing gives the chunks. A set would lose the order, so build the result with
#           a "not in" check, or use dict.fromkeys(chunk): dict keys are unique and keep insertion order.

def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        part = string[i:i + k]
        result = ''
        for c in part:
            if c not in result:
                result += c
        print(result)

    # Shorter alternative:
    # for i in range(0, len(string), k):
    #     print(''.join(dict.fromkeys(string[i:i + k])))

if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)
