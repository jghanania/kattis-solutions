# Problem: Almost Perfect
# Link: https://open.kattis.com/contests/acee7h/problems/almostperfect

import math
import sys

# List to store input numbers
input_numbers = []

# Take input and add it to list until it stops
for line in sys.stdin:
    input_numbers.append(int(line))


# Go through each number in the input list
for num in input_numbers:
    sum = 1 # Initialize sum of divisors (excluding the number itself)

    # Check divisors up to the square root of the number
    i = 2
    # I i is a divisor add it to the sum
    while i <= math.sqrt(num):
        if num % i == 0:
            sum += i
            # If the result of the division is not i, add it to the sum
            if i != num/i:
                sum += num/i
        # Go to next i
        i += 1

    # Check how far the sum is from the num and output the result
    if sum == num:
        print(f'{num} perfect')
    elif abs(sum-num) <= 2:
        print(f'{num} almost perfect')
    else:
        print(f'{num} not perfect')
