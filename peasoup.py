# Problem: G Pea Soup and Pancakes
# Link: https://open.kattis.com/contests/v499w5/problems/peasoup

numRestaurant = int(input())
found = "Anywhere is fine I guess"

for i in range(numRestaurant):
    if (found != "Anywhere is fine I guess"):
        break
    successPea = False
    successPan = False
    menuSize = int(input())
    restaurantName = input()
    for j in range(menuSize):
        item = input()
        if item == "pea soup":
            successPea = True
        elif item == "pancakes":
            successPan = True
        if successPea == True and successPan == True:
            found = restaurantName
            
print(found)
