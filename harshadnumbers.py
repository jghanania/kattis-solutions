# Problem: Harshad Numbers
# Link: https://open.kattis.com/contests/acee7h/problems/harshadnumbers

num = int(input())

while True:
    digit_sum = sum(int(digit) for digit in str(num))

    if num % digit_sum == 0:
        print(num)
        break
    else:
        num += 1

