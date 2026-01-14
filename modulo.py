# Problem: Modulo
# Link: https://open.kattis.com/contests/eo92fp/problems/modulo

distinctMod = []

for i in range(10):
    num = int(input())
    if num % 42 not in distinctMod:
        distinctMod.append(num%42)

print(len(distinctMod))
