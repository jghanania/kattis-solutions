# Problem: Leapfrog Encryption
# Link: https://open.kattis.com/contests/p6fq6m/problems/leapfrogencryption

import re

task, key = map(str, input().split())

message = input().lower()  # take message as lower case string

message = re.sub('[^a-z]', '', message)  # using regex, replace anything that is not a-z with empty string

num_key = [ord(letter) - ord('a') + 2 for letter in key] # convert key letter to position in alphabete + 1

direction = 1
available_positions = list(range(len(message)))  # list off all the available positions in new_message
used_positions = [] # list of used position for this part of the key
key_index = 0 # index of the part of the key being used
i = 1
letter_order = [] # list for the position of the original message, in the order in which the key would place them

for j in range(len(message)):
    # as long as the key isn't used up, use the current part of it
    while key_index < len(num_key):
        target_index = i * num_key[key_index] - 1   # calculate the target index in available position

        # if it exists save the selected position in used_position
        if target_index < len(available_positions):
            if direction == 1:
                next_position = available_positions[target_index]
            else:
                next_position = available_positions[direction * (target_index + 1)] # if the direction is reversed, add 1 to index and multipy by -1
            used_positions.append(next_position)
            i += 1
            break
        else:
            # once keypart is used up
            direction *= -1 # change direction
            key_index += 1 # move to next part of key
            i = 1 # reset counter

            for position in used_positions:
                available_positions.remove(position)  # remove all used position from available
                letter_order.append(position) # save the selected position
            used_positions = []  # empty the list afterward

    if key_index == len(num_key):
        # if the key is used up chose index based on direction
        if direction == 1:
            index = 0
        else:
            index = -1
        # place letter in the first or last item in available position and remove it from avaible
        letter_order.append(available_positions[index])
        del available_positions[index]

new_message = [''] * len(message)

if task == 'E':
    for k in range(len(message)):
        new_message[letter_order[k]] = message[k]
else:
    for k in range(len(message)):
        new_message[k] = message[letter_order[k]]

print(''.join(new_message))
