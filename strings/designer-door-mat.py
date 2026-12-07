# Problem: Designer Door Mat
# Link: https://www.hackerrank.com/challenges/designer-door-mat/problem
# Task: Draw an N x M door mat (M = 3N) with growing/shrinking .|. patterns and WELCOME in the middle, filled with '-'
# Approach: Pattern counts are odd numbers 1, 3, 5 ... then back down.
#           range(1, n, 2) counts up, range(n - 2, 0, -2) counts down.
#           '.|.' * i repeats the pattern; .center(m, '-') centres it and pads with dashes.

n, m = map(int, input().split())

for i in range(1, n, 2):
    print(('.|.' * i).center(m, '-'))

print('WELCOME'.center(m, '-'))

for i in range(n - 2, 0, -2):
    print(('.|.' * i).center(m, '-'))
