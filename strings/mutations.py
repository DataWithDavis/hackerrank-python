# Problem: Mutations
# Link: https://www.hackerrank.com/challenges/python-mutations/problem
# Task: Replace the character at a given position and return the new string
# Approach: Strings are immutable (string[i] = c raises TypeError), so build a new string with slicing:
#           everything before position + new character + everything after position.

def mutate_string(string, position, character):
    return string[:position] + character + string[position + 1:]

    # Alternative: convert to a list (mutable), change it, join back
    # chars = list(string); chars[position] = character; return ''.join(chars)

if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)
