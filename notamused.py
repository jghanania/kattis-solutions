# Problem: Not Amused
# Link: https://open.kattis.com/contests/eo92fp/problems/notamused

# Keep track of day
day = 0

# Try until input stops comming
try:
    while True:
        # Take input
        userInput = input()

        # If input is open, new day is started in logbook is emptied        
        if userInput == 'OPEN':
            day += 1
            logbook = {}
            
        # If input is close
        elif userInput == "CLOSE":
            # Sort logbook dict by name/key alphabetically
            logbook = {key: value for key, value in sorted(logbook.items())}

            # If this isn't the first day, print a line to space out blocks
            if day >1:
                print()
            print('Day', day) # Print the day header   

            # Go through dictionary and print the Names/Keys and there value
            for name, total_time in logbook.items():
                formatted_amount = f"${total_time * 0.1:.2f}" # Multiply time by price per minute and format to 2 decimal 
                print(f"{name} {formatted_amount}")

        # If input is anything else
        else:
            # Split input line
            direction, name, timestamp = userInput.split(' ')

            # If person entered, check if they already where in the park 
            if direction == "ENTER":
                if name not in logbook:
                    logbook[name] = -int(timestamp) # If name not in logbook, create entry
                else:
                    logbook[name] -= int(timestamp) # If name already in logbook adapt value 

            # If person left, add their to their total  
            elif direction == "EXIT":
                logbook[name] += int(timestamp) 

# Deal with input not coming anymore
except EOFError:
    pass
