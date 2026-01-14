# Problem: Coffee Cup Combo
# Link: https://open.kattis.com/contests/v499w5/problems/coffeecupcombo

lectures = int(input())
coffeeInput = input()
coffee = [int(char) for char in coffeeInput]
followedLectures = 0
cupsInHand = 0

if (1 not in coffee):
    print("0")
    exit()


for i in range(lectures):
    if (coffee[i] == 1):
        followedLectures+=1
        cupsInHand = 2
    else :
        if (cupsInHand > 0):
            followedLectures+=1
            cupsInHand-=1
print(followedLectures)
