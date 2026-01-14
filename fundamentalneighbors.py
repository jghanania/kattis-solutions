# Problem: Fundamental Neighbors
# Link: https://open.kattis.com/contests/acee7h/problems/fundamentalneighbors

import sys
import math

# List to store input numbers
input_numbers = []

# Read multiple lines of input and store them as integers in list
for line in sys.stdin:
    input_numbers.append(int(line))

# Get the square root of the biggest num in list
max_num = int(math.sqrt(max(input_numbers)))

# Boolean list to mark prime numbers (Sieve of Eratosthenes)
is_prime = [True] * (max_num + 1)

# 0 and 1 are not prime numbers
is_prime[0] = is_prime[1] = False

# Implementing the Sieve of Eratosthenes
for p in range(2, int(math.sqrt(max_num)) + 1):
    if is_prime[p]:
        for i in range(p * p, max_num + 1, p):
            is_prime[i] = False

# Create a list of prime numbers from the sieve
prime_list = [p for p in range(2, max_num + 1) if is_prime[p]]

# Go through each input number
for num in input_numbers:
    left = num # Keep track the remaining value after division
    divisor_list = [] # List to store prime factors

    # If the number itself is prime, print result and continue
    if num in prime_list:
        print(f'{num} 1')
        continue

    # Prime factorization : Go through all primes in list
    for prime in prime_list:
        if prime *prime > num: # Stop if prime exceeds square root of num
                break
        while left % prime == 0: # Divide while divisible by prime
            left //= prime
            divisor_list.append(prime)

    # If remaining number is greater than 1, it's also a prime factor
    if left > 1:
        divisor_list.append(left)

    # Count occurrences of each prime factor
    count_dict = {}
    for value in divisor_list:
        if value in count_dict:
            count_dict[value] += 1
        else:
            count_dict[value] = 1

    # Initialize neighboor and multiple it by swapped e^p
    neighbor = 1
    for key, value in count_dict.items():
        neighbor *= value ** key

    # Output
    print(f'{num} {neighbor}')
