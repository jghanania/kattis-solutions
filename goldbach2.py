# Problem: Goldbach's Conjecture
# Link: https://open.kattis.com/contests/acee7h/problems/goldbach2

# Take input and split it into list
n = int(input())
input_numbers = [int(input()) for i in range(n)]

# Get the biggest number from test cases
max_num = max(input_numbers)

# Create list of boolean marking prime nums (initialized as all true)
is_prime = [True] * (max_num + 1)

# Implement the Sieve of Eratosthenes algorithm to find all primes up to max_num
p = 2
# Loop until p^2 is greater than max_num
while (p * p <= max_num): 
    # If p is still marked as prime
    if is_prime[p]:
        # Mark all multiples of p as non-prime
        for i in range(p * p, max_num + 1, p):
            is_prime[i] = False
    p += 1

# Create a list of all prime numbers from the sieve
prime_list = [p for p in range(2, max_num + 1) if is_prime[p]]
# Convert the prime list to a set for faster lookup
prime_set = set(prime_list)

# Go through each input number
for num in input_numbers:

    combination_list = [] # Initialize list to store valid prime pairs

    # Go through the prime numbers
    for prime in prime_list:
        if prime > num // 2: 
            break # Stop if the prime exceeds half of num (to avoid duplicates)
        # Check if the complement is also prime
        if (num - prime) in prime_set:
            combination_list.append(str(prime) + '+' + str(num - prime))

    # Count and display the number of representations
    representations = len(combination_list)
    print(f'{num} has {representations} representation(s)')

    # Print each valid representation
    for combi in combination_list:
        print(combi)
    print()

