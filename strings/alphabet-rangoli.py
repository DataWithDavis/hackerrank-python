# Problem: Alphabet Rangoli
# Link: https://www.hackerrank.com/challenges/alphabet-rangoli/problem
# Task: Print a diamond of letters of the given size, 'a' in the centre, filled with '-'
# Approach: For row i take the last i+1 letters, write them backwards then forwards (part[::-1] + part[1:]),
#           join with '-', centre to width 4*size-3 with '-'. Bottom half = top rows reversed, skipping the middle (rows[-2::-1]).

def print_rangoli(size):
    letters = 'abcdefghijklmnopqrstuvwxyz'[:size]
    width = 4 * size - 3
    rows = []
    for i in range(size):
        part = letters[size - 1 - i:]
        row = '-'.join(part[::-1] + part[1:])
        rows.append(row.center(width, '-'))
    print('\n'.join(rows + rows[-2::-1]))

if __name__ == '__main__':
    n = int(input())
    print_rangoli(n)
