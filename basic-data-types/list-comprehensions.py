# Problem: List Comprehensions
# Link: https://www.hackerrank.com/challenges/list-comprehensions/problem
# Task: Print all [i, j, k] with 0<=i<=x, 0<=j<=y, 0<=k<=z where i + j + k != n
# Approach: One list comprehension = three nested loops plus a filter (like SELECT ... FROM ... WHERE).
#           range(x + 1) because range stops before its end value.

if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    print([[i, j, k] for i in range(x + 1) for j in range(y + 1) for k in range(z + 1) if i + j + k != n])
