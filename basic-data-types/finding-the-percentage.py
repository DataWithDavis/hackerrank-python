# Problem: Finding the percentage
# Link: https://www.hackerrank.com/challenges/finding-the-percentage/problem
# Task: Print the average mark of the queried student to 2 decimal places
# Approach: Dictionary lookup by name (student_marks[query_name]), average = sum / len,
#           f"{value:.2f}" always shows exactly 2 decimals (56 -> 56.00).

if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()

    marks = student_marks[query_name]
    print(f"{sum(marks) / len(marks):.2f}")
