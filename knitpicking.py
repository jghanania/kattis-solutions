# Problem: Knitpicking
# Link: https://open.kattis.com/contests/iju6a9/problems/knitpicking

# Take number of incoming input
n = int(input())

# Initialize sock dictionary
socks = {}
for i in range(n):
    # Split input into list
    line = input().split()

    # If the sock type (line[0]) is not already in the dictionary, initialize it
    if line[0] not in socks:
        socks[line[0]] = {'any': 0, 'left': 0, 'right': 0}

    # Update the count of the sock based on its side (left, right, or any)
    socks[line[0]][line[1]] = int(line[2])

# Variable to keep track of how many socks we need to draw
sock_to_draw = 0
# Flag to track if it's possible to draw a valid pair
possible = False

# Loop through each sock type in the dictionary
for sock, data in socks.items():
    # If this sock as at least 1 of type any
    if data['any'] > 0:
        # And at least one left or right
        if data['left'] > 0 or data['right'] > 0:
            # Add to max the biggest number of left or right socks to draw (e.g. could draw all right socks before find pair)
            sock_to_draw += max(data['left'], data['right'])
            possible = True # Finding pair is possible

        # Else if there more that 1 any 
        elif data['any'] > 1:
            # add 1 to socks to draw as you could only draw one any before finding pair
            sock_to_draw += 1
            possible = True # Finding pair is possible

        # Else if there is only one any, add it to sock to draw but pair is not yet possible
        elif data['any'] == 1:
            sock_to_draw += 1

    # If no any, but at least one left and right
    elif data['left'] > 0 and data['right'] > 0:
        # Add the bigger number of the 2 to the count
        sock_to_draw += max(data['left'], data['right'])
        possible = True # Finding pair is possible

    # Else if there only left or right socks add them to count, but pair isn't yet garantied
    elif data['left'] > 0 or data['right'] > 0:
        sock_to_draw += max(data['left'], data['right'])

# If possible was change print count + 1 (the last sock to draw to garanty a pair)
if possible:
    print(sock_to_draw + 1)

# Else print impossible
else:
    print('impossible')
