# Problem: Perfect Pth Powers
# Link: https://open.kattis.com/contests/acee7h/problems/perfectpowers

import math

while (num := int(input())) != 0:
    # Determine if the number is negative
    is_negative = num < 0
    abs_num = abs(num)  # Work with the absolute value

    # Calculate maximum possible power for the absolute value of num
    max_p = int(math.log2(abs_num)) + 1

    found = False
    for i in range(max_p, 1, -1):
        # For negative numbers, only consider odd powers
        if is_negative and i % 2 == 0:
            continue

        # Estimate base as the i-th root of the absolute value of num
        base = round(abs_num ** (1 / i))

        # Check both rounded and rounded-1 cases to handle precision issues
        for candidate_base in [base, base - 1, base + 1]:
            # Restore the sign if we're dealing with a negative number
            candidate_base = -candidate_base if is_negative else candidate_base

            # Verify if candidate_base ** i == num
            if candidate_base ** i == num:
                print(i)
                found = True
                break

        if found:
            break

    # Fallback case if no power found (shouldn't usually happen)
    if not found:
        print(1)  # This is for non-perfect powers
