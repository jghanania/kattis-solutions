# Problem: Spritt
# Link: https://open.kattis.com/contests/eo92fp/problems/spritt

n, x = map(int, input().split( ))
needed = 0

for i in range(n):
    needed+= int(input())

if (needed > x):
    print('Neibb')
else:
    print('Jebb')
