# Problem: Find the Runner-Up Score!
# Link: https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem
# Task: Print the second-highest distinct score
# Approach: set() removes duplicates (the top score may repeat), sorted() orders them, [-2] is second from the end.
#           Same idea as SQL "second highest salary": MAX(...) WHERE value < (SELECT MAX(...)).

if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    print(sorted(set(arr))[-2])
