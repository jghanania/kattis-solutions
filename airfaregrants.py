# Problem: Airfare Grants
# Link: https://open.kattis.com/contests/p6fq6m/problems/airfaregrants

n = int(input())

prices = []
for i in range(n):    # Save all prices in list
    prices.append(int(input()))

price = min(prices) - max(prices)//2  # calculate price to pay 

if price > 0:    # print price if its above 0 else print 0
    print(price)
else:
    print(0)
