# Problem: Veci
# Link: https://open.kattis.com/contests/acee7h/problems/veci

num = input()

digits = list(num)
n = len(digits)

# Find the rightmost digit that is smaller than the digit to its right
i = n - 2
while i >= 0 and digits[i] >= digits[i + 1]:
    i -= 1

# If none is found, this is the largest permutation possible
if i == -1:
    print(0)
    exit()

# Find the smallest digit on the right side of digits[i] that is larger than digits[i]
j = n - 1
while digits[j] <= digits[i]:
    j -= 1

# Swap digits[i] and digits[j]
digits[i], digits[j] = digits[j], digits[i]

# The digit after i are now ordered from biggest to smallest so reverse the sequence after position i
digits = digits[:i + 1] + digits[i + 1:][::-1]

print(''.join(digits))
