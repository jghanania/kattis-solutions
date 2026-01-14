# Problem: Oooh I See
# Link: https://open.kattis.com/contests/p6fq6m/problems/ooohisee

row, col = map(int, input().split())

treasure_map = []
for i in range(row):  # take input in list
    treasure_map.append(input())

solution = 0
solution_coord = ''
for i in range(1, row - 1): # start at 1 and end at row - 1 to avoid checking border
    for j in range(1, col - 1):
        if treasure_map[i][j] == 'O':  # if letter O, skip
            continue
        elif treasure_map[i][j] == '0': # if digit 0 check all surounding fields
            found = True
            if treasure_map[i - 1][j] == '0' \
                    or treasure_map[i - 1][j - 1] == '0' \
                    or treasure_map[i - 1][j] == '0' \
                    or treasure_map[i - 1][j + 1] == '0' \
                    or treasure_map[i][j - 1] == '0' \
                    or treasure_map[i][j + 1] == '0' \
                    or treasure_map[i + 1][j - 1] == '0' \
                    or treasure_map[i + 1][j] == '0' \
                    or treasure_map[i + 1][j + 1] == '0':
                found = False # set to false if a digit 0 is found next to it
            if found == True: # if none is found field is possible solution
                solution += 1
                solution_coord = f"{i+1} {j+1}" # + 1 because array start at 0


if solution == 1: # if only one solution was found print it else print message
    print(solution_coord)
elif solution == 0:
    print("Oh no!")
else:
    print(f"Oh no! {solution} locations")
