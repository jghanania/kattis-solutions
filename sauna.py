# Problem: Sauna
# Link: https://open.kattis.com/contests/p6fq6m/problems/sauna

n = int(input()) # get number of incoming input
input_numbers = []
for i in range(n):
    input_numbers.extend(int(num) for num in input().split()) #split and but input number as int into list

#set min and max to the first two num
min = input_numbers[0]
max = input_numbers[1]

# start at the 3rd number and increment by 2
for i in range(2, 2*n, 2):
    if min < input_numbers[i]:
        min = input_numbers[i] # if next min is higher, replace min
    if max > input_numbers[i+1]:
        max = input_numbers[i+1] # if next max is lower, replace max
    if min > max:
        print('bad news') # if max is now lower than min, exit
        exit()

possibilities = max - min + 1 # number of possibilities and print result
print(f'{possibilities} {min}')
