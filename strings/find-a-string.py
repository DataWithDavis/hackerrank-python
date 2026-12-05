# Problem: Find a string
# Link: https://www.hackerrank.com/challenges/find-a-string/problem
# Task: Count occurrences of sub_string in string, including overlapping matches
# Approach: str.count() skips overlaps ("ABCDCDC".count("CDC") == 1, correct answer is 2),
#           so slide a window of len(sub_string) across every position and count exact matches.

def count_substring(string, sub_string):
    count = 0
    n = len(sub_string)
    for i in range(len(string) - n + 1):
        if string[i:i + n] == sub_string:
            count += 1
    return count

if __name__ == '__main__':
    string = input().strip()
    sub_string = input().strip()

    count = count_substring(string, sub_string)
    print(count)
