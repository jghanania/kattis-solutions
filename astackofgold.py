# Problem: A Stack of Gold
# Link: https://open.kattis.com/contests/p6fq6m/problems/astackofgold

w , s = map(int, input().split( )) # split input line into two int

gold_coin_weight = 29370
tungsten_coin_weight = 29260

for i in range(1, s+1):  # start loop at 1
    # if remainder after removing i * gold coin weight is divisible by tungsten coin weight, i was the correct stack
    if (w - i * gold_coin_weight) % tungsten_coin_weight == 0:
        print(i)
        exit()
