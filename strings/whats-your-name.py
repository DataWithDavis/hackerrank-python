# Problem: What's Your Name?
# Link: https://www.hackerrank.com/challenges/whats-your-name/problem
# Task: Print "Hello firstname lastname! You just delved into python."
# Approach: f-string inserts variables into text with { }.
#           This function PRINTS (the caller doesn't print), unlike functions whose result the caller prints.

def print_full_name(first, last):
    print(f"Hello {first} {last}! You just delved into python.")

if __name__ == '__main__':
    first_name = input()
    last_name = input()
    print_full_name(first_name, last_name)
