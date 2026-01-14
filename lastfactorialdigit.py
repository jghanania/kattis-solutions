# Problem: Last Factorial Digit
# Link: https://open.kattis.com/contests/acee7h/problems/lastfactorialdigit

n = int(input())

for i in range(n):
    num = int(input())

    last_digit = 1
    for j in range(1, num + 1):
        last_digit =  (last_digit*j) % 10
    
    print(last_digit)

