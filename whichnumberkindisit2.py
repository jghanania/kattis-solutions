# Problem: Which Number Kind Is It?
# Link: https://open.kattis.com/contests/p6fq6m/problems/whichnumberkindisit2

t = int(input())

for i in range(t):
    n = int(input())
    output = ''
    if n % 2 != 0:      # If n is not divisible by 2, add O to output
        output += 'O'

    if (n ** 0.5).is_integer():   # If square root is int, add S to output
        output += 'S'

    if output:
        print(output)  # print output if not empty
    else:
        print('EMPTY') # else print EMPTY
