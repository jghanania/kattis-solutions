# Problem: Simple Addition
# Link: https://open.kattis.com/contests/eo92fp/problems/simpleaddition

# Take input as string
a = input()
b = input()

# Keep track of remainder if sum of digits is double digits 
remainder = 0

# Initialize result string
result = ''

# Equalize length by adding 0s in front of shorter string
if (len(a)>len(b)):
    b = '0' * (len(a)-len(b)) + b
else:
    a = '0' * (len(b)-len(a)) + a

# Reverse order of digits
a = a[::-1]
b = b[::-1]


# Go through all digit pair and add them up plus remainder from previous addition
for i in range(len(a)):
    digit = int(a[i]) + int(b[i]) + remainder
    # Add last digit of result to result string
    result += str(digit%10)
    remainder = digit // 10 # Keep remainder for next additiont

# Add last remainder to the string
if remainder != 0:
    result += str(remainder)

# Reverse order of digits again
result = result[::-1]

# Output
print(result)
