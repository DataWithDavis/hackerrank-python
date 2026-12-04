# Problem: Nested Lists
# Link: https://www.hackerrank.com/challenges/nested-list/problem
# Task: Print the name(s) of students with the second-lowest grade, alphabetically, one per line
# Approach: Store [name, score] pairs in a nested list; distinct sorted scores [1] = second lowest;
#           then print matching names sorted. Unpacking: for name, score in records.

if __name__ == '__main__':
    records = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        records.append([name, score])

    second = sorted(set(score for name, score in records))[1]

    for name in sorted(name for name, score in records if score == second):
        print(name)
