# Problem: Older Brother
# Link: https://open.kattis.com/contests/acee7h/problems/olderbrother

import math

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    if num <= 3:
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

# Function to check if `n` is a power of `base`
def is_power_of(n, base):
    power = base
    while power < n:
        power *= base
    return power == n

# Take input number
n = int(input())

# Check if `n` is a prime number
if (is_prime(n)):
    print('yes')
    exit()
    
# Iterate through numbers and check if `n` is a power of any prime
for prime in range(2, int(n ** 0.5) + 1):
    if is_prime(prime): # Ensure prime base
        if is_power_of(n, prime): # Check if `n` is a power of this prime
            print('yes')
            exit()

# If no condition is met, print 'no'
print('no')
