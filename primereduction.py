# Problem: Prime Reduction
# Link: https://open.kattis.com/contests/acee7h/problems/primereduction

def generate_primes(limit):
    # Generate primes up to `limit` using a sieve
    is_prime = [True] * (limit + 1)
    for p in range(2, int(limit ** 0.5) + 1):
        if is_prime[p]:
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
    return [p for p in range(2, limit + 1) if is_prime[p]]  # List of primes instead of a set


def get_prime_factors_sum(n, prime_list):
    # Calculate the sum of prime factors of `n`
    factors_sum = 0
    for prime in prime_list:
        while n % prime == 0:
            factors_sum += prime
            n //= prime
        if prime * prime > n:  # Stop if prime exceeds sqrt(n)
            break
    if n > 1:  # If n is a prime number greater than sqrt(n)
        factors_sum += n
    return factors_sum


# Collect input numbers until 4 is entered
input_numbers = []
while (n := int(input())) != 4:
    input_numbers.append(n)


# Generate primes up to the square root of the largest number
max_num = max(input_numbers)
primes_list = generate_primes(int(max_num ** 0.5) + 1)

# Process each input number
for num in input_numbers:
    cycle = 1
    while num not in primes_list:
        factors_sum = get_prime_factors_sum(num, primes_list)
        if factors_sum == num:
            break
        else:
            num = factors_sum
        cycle += 1
    print(f'{num} {cycle}')
