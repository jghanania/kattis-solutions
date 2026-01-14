# Problem: N-sum
# Link: https://open.kattis.com/contests/acee7h/problems/nsum

n = input()

numbers_list = [int(num) for num in input().split()]

sum_of_nums = 0
for num in numbers_list:
    sum_of_nums += num

print(sum_of_nums)
