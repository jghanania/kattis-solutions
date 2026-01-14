# Problem: Meow Factor
# Link: https://open.kattis.com/contests/acee7h/problems/meowfactor

from math import ceil

# Take input
num = int(input())

# Initialize i as the 9th root of num (rounded up)
# use ceil because of imprecise handling of roots
i = int(ceil(num ** (1 / 9)))

# Iterate downwards to find the largest integer i such that i^9 divides num
while True:
    if num % (i ** 9) == 0: # Check if i^9 is a divisor of num
        print(i) # If yes print i and stop
        break
    else:
        i -= 1 # Else go down to next i and check again
