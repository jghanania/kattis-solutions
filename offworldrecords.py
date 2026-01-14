# Problem: Off-World Records
# Link: https://open.kattis.com/contests/eo92fp/problems/offworldrecords

# Split input
n, currentRecord, previousRecord  = map(int, input().split( ))

# Initialize number of new record
newRecords = 0

# For each new attempt, take score an check if its higher the sum of previous two
for i in range(n):
    score = int(input())
    if score > (currentRecord + previousRecord):
        # If it is, increase number of new record and change current and previous
        newRecords += 1
        previousRecord = currentRecord
        currentRecord = score

# Output
print(newRecords)
