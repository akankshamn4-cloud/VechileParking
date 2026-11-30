vehicle = input("Enter vehicle type: ")
duration = int(input("Enter parking duration in hours: "))
vehicle_no = input("Enter vehicle number: ")
if vehicle == "Two-wheeler":
    rate = 20
elif vehicle == "Four-wheeler":
    rate = 50
elif vehicle == "Heavy vehicle":
    rate = 100
else:
    rate = 0
total = rate * duration
print("Vehicle Type:", vehicle)
print("Vehicle Number:", vehicle_no)
print("Duration:", duration, "hours")
print("Total Parking Fee: Rs.", total)