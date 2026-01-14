# Problem: Guess the Number
# Link: https://open.kattis.com/contests/eo92fp/problems/guess

low = 1
high = 1000
for i in range(10):
    guess = round((low+high)/2)
    print(guess)

    response = input()

    if response == "lower":
        high = guess -1
    elif response == "higher":
        low = guess + 1
    else:
        break
