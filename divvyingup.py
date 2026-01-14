# Problem: Divvying Up
# Link: https://open.kattis.com/contests/eo92fp/problems/divvyingup

# Take number of contest as input
n = int(input())

# Initialize winning
winnings = 0

# Split input into list
contestWinnings = [int(num) for num in input().split()]

# Sum up all winnings
for num in contestWinnings:
    winnings += num

# If sum is divisible by 3 print yes otherwise no
if (winnings%3 == 0):
    print('yes')
else:
    print('no')
