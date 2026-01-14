# Problem: The Easiest Problem Is This One
# Link: https://open.kattis.com/contests/acee7h/problems/easiest

def sum_of_digits(num):
    return sum([int(digit) for digit in str(num)])


input_numbers = []
while (num := int(input())) != 0:
    input_numbers.append(num)

for num in input_numbers:
    sum_num = sum_of_digits(num)
    i = 11
    while True:
        if sum_of_digits(i * num) == sum_num:
            print(i)
            break
        else:
            i += 1
