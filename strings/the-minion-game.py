# Problem: The Minion Game
# Link: https://www.hackerrank.com/challenges/the-minion-game/problem
# Task: Kevin scores substrings starting with a vowel, Stuart with a consonant; print the winner and score, or Draw
# Approach: Don't list substrings (O(n^2), times out). The number of substrings starting at position i is len(string) - i,
#           so one pass with enumerate adds n - i to the right player. O(n).
#           BANANA: Stuart 6+4+2 = 12, Kevin 5+3+1 = 9.

def minion_game(string):
    vowels = 'AEIOU'
    n = len(string)
    kevin = stuart = 0

    for i, c in enumerate(string):
        if c in vowels:
            kevin += n - i
        else:
            stuart += n - i

    if kevin > stuart:
        print("Kevin", kevin)
    elif stuart > kevin:
        print("Stuart", stuart)
    else:
        print("Draw")

if __name__ == '__main__':
    s = input()
    minion_game(s)
