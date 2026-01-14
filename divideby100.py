# Problem: Divide by 100...
# Link: https://open.kattis.com/contests/spubv8/problems/
n = input()
m = input()

# if divider is 1 just print n and exit
if m == "1":
    print(n)
    exit()

# get the length of the divider minus 1 to know how many digits get moved to decimal
decimals = len(m) - 1

a = n[:-decimals]  # digits before decimal point
if a == "": # if empty replace with 0
    a = "0"
b = n[-decimals:] # digits after decimal point

# if b is smaller than the number of decimals, add 0s in front
if len(b) < decimals:
    b = (decimals - len(b)) * "0" + b

# check decimal in reverse oder to remove 0, until a digit other than 0 is found or the string is empty
while b != "":
    if b[-1]== "0":
        b = b[:-1]
    else:
        break

if b == "":
    print(a) # if there are no decimals left, just print a
else:
    print(a + "." + b) # else print a and b with a decimal point in between
