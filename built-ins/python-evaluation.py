# Problem: Python Evaluation
# Link: https://www.hackerrank.com/challenges/python-eval/problem
# Task: Read a line of Python code and run it (e.g. "print(2 + 3)" -> 5)
# Approach: eval() runs a string as Python code.
# Caution: never eval() untrusted input in real code (it runs anything);
#          to parse values from text safely, use ast.literal_eval.

eval(input())
