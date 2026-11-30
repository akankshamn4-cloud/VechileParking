RATES = {"two-wheeler": 20, "four-wheeler": 50, "heavy vehicle": 100}
 
 
def calculate_fee(vehicle, hours):
    """Return total fee. Unknown vehicle type gives 0."""
    return RATES.get(vehicle.strip().lower(), 0) * hours
 
 
if __name__ == "__main__":
    vehicle = input("Enter vehicle type (Two-wheeler/Four-wheeler/Heavy vehicle): ")
    vehicle_no = input("Enter vehicle number: ")
    hours = int(input("Enter parking duration in hours (number only, e.g. 48): "))
    if vehicle.strip().lower() not in RATES:
        print("Invalid vehicle type")
    else:
        total = calculate_fee(vehicle, hours)
        print("Vehicle Type:", vehicle)
        print("Vehicle Number:", vehicle_no)
        print("Duration:", hours, "hours")
        print("Total Parking Fee: Rs.", total)
