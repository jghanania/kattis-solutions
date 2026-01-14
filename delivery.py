# Problem: Postal Delivery
# Link: https://open.kattis.com/contests/eo92fp/problems/delivery


def deliverMail(locationArray, space):
    # Initialization variables
    travel = 0 # Travel Distance
    planedTrip = 0 # Length of the currently considered trip
    inStorage = 0 # 

    stops = len(locationArray)

    # Goes through all locations
    for i in range(stops):
        # If there more space in the truck for currently considered location
        if inStorage + locationArray[i][1] <= space:
            inStorage += locationArray[i][1] # Add load to car
            planedTrip = max(planedTrip, locationArray[i][0]) # Check if there is already a planned trip that is further 
            continue
        # If theres not enough space left 
        else:
            # Add the currently planned trip to the total travel twice (there and back) 
            travel += 2*max(planedTrip, locationArray[i][0])
            planedTrip = 0 # Reset planned trip
            # Remove from currently considered location the space that was left for the trip
            locationArray[i][1] -= space - inStorage 
            inStorage = 0 # Empty storage

        # As long as currently considered location still as more load that car has space
        while locationArray[i][1] >= space:
            travel += 2*locationArray[i][0] # Add there and back trip to travel
            locationArray[i][1] -= space # Remove one car load from location load
        
        inStorage += locationArray[i][1] # Add potential rest to the storage
        if inStorage > 0:
            planedTrip = locationArray[i][0] # If there is a rest, next planned trip is to this location 
        
    # Once we gone through all location, if there is a rest, add last planned trip to travel
    if inStorage > 0:
        travel += 2*planedTrip

    return travel


# Input
n, space = map(int, input().split( ))

# Initialize list for locations 
negativeLocations = []
positiveLocations = []


for i in range(n):
    # Take input
    x , t = map(int, input().split( ))

    # Separate Location into negative and positive, as going from one the other would go other shop
    if x > 0:
        positiveLocations.append([x, t])
    else:
        negativeLocations.append([abs(x), t])

# Sort positions, so that we start with furthest
negativeLocations.sort(key=lambda pair: pair[0], reverse=True)
positiveLocations.sort(key=lambda pair: pair[0], reverse=True)

# Add tavel distance to result
result = deliverMail(negativeLocations, space)
result += deliverMail(positiveLocations, space)

# Output
print(result)
