# Problem: String Split and Join
# Link: https://www.hackerrank.com/challenges/python-string-split-and-join/problem
# Task: Replace every space with a hyphen using split and join
# Approach: line.split(" ") -> list of words; "-".join(list) glues them with hyphens.
#           join is called on the separator ("-".join(words)), not on the list.

def split_and_join(line):
    return "-".join(line.split(" "))

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
