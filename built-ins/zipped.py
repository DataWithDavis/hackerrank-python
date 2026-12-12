# Problem: Zipped!
# Link: https://www.hackerrank.com/challenges/zipped/problem
# Task: Marks come one line per subject (columns = students); print each student's average
# Approach: zip(*marks) transposes the table (rows <-> columns), so each item is one student's marks.
#           float() because marks can have decimals; sum / len gives the average.
#           pandas equivalent: df.T / df.mean(axis=0).

n, x = map(int, input().split())
marks = [list(map(float, input().split())) for _ in range(x)]

for student in zip(*marks):
    print(sum(student) / len(student))
