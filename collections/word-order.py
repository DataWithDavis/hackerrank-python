# Problem: Word Order
# Link: https://www.hackerrank.com/challenges/word-order/problem
# Task: Print the number of distinct words, then each word's count in order of first appearance
# Approach: collections.Counter counts occurrences and keeps first-seen order;
#           len() = distinct words, print(*values) prints counts space-separated.
#           SQL equivalent: GROUP BY word with COUNT(*); Pandas: value_counts().

from collections import Counter

n = int(input())
counts = Counter(input().strip() for _ in range(n))

print(len(counts))
print(*counts.values())
