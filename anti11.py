# Problem: Ocean's Anti-11
# Link: https://open.kattis.com/contests/spubv8/problems/anti11


# This follows a fibonacci sequence
# For length n if the first char is 0 the rest can be all comb from n - 1
# if the first char is 1, next must be 0 so rest n - 2 can be any comb
# so solution_for(n) = solution_for(n-1) + solution_for(n-2)

def binary_strings(n):
    if n == 1:
        return 2
    if n == 2:
        return 3

    # Initialize the first two values
    n_2, n_1 = 2, 3

    # Compute the Fibonacci sequence up to f(n)
    for _ in range(3, n + 1):
        current = n_1 + n_2
        n_2, n_1 = n_1, current

    return current


n = int(input())

for i in range(n):
    num = int(input())
    print(binary_strings(num)%1000000007)
