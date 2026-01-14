# Problem: Welcome Sign
# Link: https://open.kattis.com/contests/p6fq6m/problems/welcomesign

r , c = map(int, input().split( )) # split first line into two int

messages = []

for i in range(r):
    messages.append(input()) # put the r strings into list

offset = 0 # set first left offset to 0

for mes in messages:
    padding = c - len(mes)
    if padding == 0:    # if there is no . padding just print message
        print(mes)
    elif padding % 2 == 0:  # if padding is even, divide padding by 2
        print((padding // 2) * '.' + mes + (padding // 2) * '.')
    else:   # if padding is odd, divide by two and add offset on the left, and XOR of offset on right
        print((offset + padding // 2) * '.' + mes + ((offset ^ 1) + padding // 2) * '.')
        offset = offset ^ 1 # using XOR operater, toggle between 1 and 0
