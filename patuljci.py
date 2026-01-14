# Problem: Patuljci
# Link : https://open.kattis.com/contests/v499w5/problems/patuljci

list = []
i = 1
sum = 0

for i in range(9):
    list.append(int(input()))
 
for x in list:
    sum = sum + x

for y in range(9):
    if (len(list)<9):
        break
    if (sum - list[y] > 100):
        for z in range(9):
            if (len(list)<9):
                break
            if (z != y):
                if (sum - list[y] - list[z] == 100):
                    list.pop(z)
                    list.pop(y)
                    
                    break

for r in list:
    print(r)
