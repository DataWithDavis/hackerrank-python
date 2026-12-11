# Problem: Athlete Sort
# Link: https://www.hackerrank.com/challenges/python-sort-sort/problem
# Task: Sort the rows of an N x M table by the k-th column (0-indexed) and print them; ties keep their original order
# Approach: sorted(arr, key=lambda r: r[k]) sorts by column k (like SQL ORDER BY / pandas sort_values).
#           Python's sort is stable, so ties stay in input order automatically. print(*row) prints space-separated.

if __name__ == '__main__':
    nm = input().split()
    n = int(nm[0])
    m = int(nm[1])

    arr = []
    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    k = int(input())

    for row in sorted(arr, key=lambda r: r[k]):
        print(*row)
