# Problem: Bracket Matching
# Link: https://open.kattis.com/contests/spubv8/problems/bracketmatching

n = int(input())

brackets = input()

open_brackets = "" # keep track of currently open brackets

for i in range(n):
    if brackets[i] == '(' or brackets[i] == '[' or brackets[i] == '{': # if new bracket get opened, add it to open_brackets
        open_brackets += brackets[i]
    else: # else if closing brackets match the last opened, remove last opened
        if open_brackets and (
                (open_brackets[-1] == '(' and brackets[i] == ')') or
                (open_brackets[-1] == '[' and brackets[i] == ']')or
                (open_brackets[-1] == '{' and brackets[i] == '}')
        ):
            open_brackets = open_brackets[:-1]
        else: # if it doesn't match sequence is invalid
            print('invalid')
            exit()

if open_brackets == '': # if all brackets were closed print valid
    print('valid')
else:
    print('invalid')

