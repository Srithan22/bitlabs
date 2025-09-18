def calculate_fare(distance):
    base_fare = 50
    per_km = 10
    return base_fare + (distance * per_km)

def total_fares(trips):
    fares = [calculate_fare(d) for d in trips]
    total = sum(fares)
    return fares, total


if __name__ == "__main__":
    trips = [5, 10, 3]
    fares, total = total_fares(trips)
    for i, fare in enumerate(fares, start=1):
        print(f"Trip {i}: ${fare}")
    print("Total Fare:", f"${total}")
