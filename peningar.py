# Problem: Peningar
# Link: https://open.kattis.com/contests/spubv8/problems/peningar

n, d = map(int, input().split())

fields = [int(num) for num in input().split()]

# start at 0 index and money
i = 0
money = 0

while fields[i] != 0: # as long as we dont encounter an empty field
    money += fields[i] # add the field to money and set it to 0
    fields[i] = 0
    i = (i + d) % n # index is rest from division (if n is bigger rest is i + d)

print(money)
