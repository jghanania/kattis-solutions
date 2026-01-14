# Problem: Yoda
# Link: https://open.kattis.com/contests/eo92fp/problems/yoda

# Take input as a list of strings (the digits of the numbers)
a = list(input())
b = list(input())

# Take length of the smallest of the two
c = min(len(a), len(b))

# Starting from the back , compare the value of each digit, and if one is smaller replace it with # (avoids positions in list shifting)
for i in range(1, c+1):
    if int(a[-i]) > int(b[-i]):
        b[-i] = '#'
    elif int(a[-i]) < int(b[-i]):
        a[-i] = '#'

# Remove all all #s
a = [item for item in a if item != '#']
b = [item for item in b if item != '#']

# R a list became empty print YODA
if not a:
    print('YODA')
# Else print the int value of the digit joined
else:
    print(int(''.join(a)))

# Same for b
if not b:
    print('YODA')
else:
    print(int(''.join(b)))
