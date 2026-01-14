# Problem: Öfugsnúið
# Link: https://open.kattis.com/contests/acee7h/problems/ofugsnuid

lines = int(input())
input_numbers = []
for n in range(lines):
    input_numbers.append(input())

for i in range(1, lines + 1):
    print(input_numbers[-i])
