# Problem: How Many Digits?
# Link: https://open.kattis.com/contests/acee7h/problems/howmanydigits

import sys
import math

def factorial_digit_count(n):

    # Math.lgamma(Number) = math.ln( (Number – 1)! )
    log_sum = math.lgamma(n+1)/math.log(10)

    # The number of digits is the floor of the log_sum plus 1
    return math.floor(log_sum) + 1


for line in sys.stdin:
    print(factorial_digit_count(int(line)))
