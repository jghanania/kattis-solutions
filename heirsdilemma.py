# Problem: Heir's Dilemma
# Link: https://open.kattis.com/contests/iju6a9/problems/heirsdilemma

# Function to check if a number is divisible by each of its digits
def is_div_by_digits(n):
    for digit in str(n):
        if int(digit) == 0:
            return False
        if n % int(digit) != 0:
            return False
    return True

# Function to choose the next digit in the combination
def choose_next_digit(n, l, h, current_digit, available_digits, combination_number):
    # Try all avaible digits
    for digit in available_digits:
        # Create new number by adding n
        new_n = int(str(n) + str(digit))
         low = int(str(l)[:current_digit + 1])  # Compare with the partial lower bound
        high = int(str(h)[:current_digit + 1])  # Compare with the partial upper bound

        if new_n < low or new_n > high: # If the new number is out of the bounds, skip it
            continue
        # Else if we just added a 6th digit, and the new num is not the original l or h and is valid
        elif current_digit == 5 and new_n != l and new_n != h and is_div_by_digits(new_n):
            combination_number += 1 # Add 1 to possible combination
        # Else check next digit recursively
        else:
            combination_number = choose_next_digit(new_n, l, h, current_digit + 1, [x for x in available_digits if x != digit], combination_number)
    # Once it went through all available digits, return result
    return combination_number

# Take bound input
l, h = map(int, input().split())

# Create a set of all digits 1 to 9
available_digits = set(range(1, 10))
combinations_number = 0 # count possible combination

# Check if low boundary is divisible by its digit
if is_div_by_digits(l):
    combinations_number += 1 # If it is add 1 to combination number
# Same with h if h isnt equal to l
if is_div_by_digits(h) and l != h:
    combinations_number += 1

# Compare each digit of l and h to find the first place where they differ
i = 0
while i < len(str(l)):
    if int(str(l)[i]) == int(str(h)[i]):
        if int(str(l)[i]) in available_digits:
            # Remove digits already used, as the tested combinations need to be in between
            available_digits.discard(int(str(l)[i]))
        i += 1
    else:
        break

# If we reche the end (i.e. all digits are the same, print the result)
if i == 6:
    print(combinations_number)
    exit()

# Else look for the next digit starting from the ith place 
combinations_number = choose_next_digit(str(l)[:i], l, h, i, available_digits, combinations_number)

# Output
print(combinations_number)
