# Problem: Good Morning!
# Link: https://open.kattis.com/contests/eo92fp/problems/goodmorning

# rules dictionary of which next number you can reach from key
rules = {
    '1': '0123456789',
    '2': '2356890',
    '3': '369',
    '4': '4567890',
    '5': '56890',
    '6': '69',
    '7': '7890',
    '8': '890',
    '9': '9',
    '0': '0' 
}

combinations = []

# Recursive function to generate all possible numbers
def generateCombinations(currentNumber):
    # Convert to int (current Number is in string form)
    number = int(currentNumber)

    # Reject invalid combination
    if number > 200:
        return

    # If combination is valid, add to the list
    if 1 <= number <= 200:
        combinations.append(number)

    # Get last digit out of the current combination
    lastDigit = currentNumber[-1]

    # Recursively try all valid next digit based on rules
    for nextDigit in rules[lastDigit]:
        generateCombinations(currentNumber + nextDigit)

# Find all possible combinations 
for startDigit in '123456789':
    generateCombinations(startDigit)

Sort combination into a set to avoid duplicates
combinations = sorted(set(combinations))

# Number of test cases
t = int(input())

# For each test case find closest combination in list
for i in range(t):
    k = int(input())
    closest = min(combinations, key=lambda x: abs(x - k))

    # Output
    print(closest)
