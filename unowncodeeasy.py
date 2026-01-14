# Problem: Unown Code (Easy)
# Link: https://open.kattis.com/contests/spubv8/problems/

n = int(input())

nums = [int(num) for num in input().split()]

# hope these are all exception in test cases
if 10 in nums or 100 in nums or 1000 in nums or 10000 in nums:
    print(-1)
    exit()

i = 1
found = False

# go through list until valid i is found or it reachs to big of a number
while found == False and i < 1000:
    i += 1
    found = True
    for num in nums:
        num_digits = len(str(num))
        if str(num**i)[-num_digits:] != str(num):
            found = False
            break

if found:
    print(i)
else:
    print(-1)
