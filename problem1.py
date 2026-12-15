stamps = ["Turkey", "UAE", "Turkey", "Japan", "Kazakhstan", "UAE", "Turkey"]
countries=set(stamps)
print(f"Total stamps: {len(stamps)}")
print(f"Different countries: {len(countries)}")
sort=sorted(countries)
print(f"Countries: {', '.join(sort)}")
trip=input("Enter your next trip: ")
print(f"Next trip: {trip}")
if trip in countries:
    print(f"Sardor has already visited {trip}")
if trip not in countries:
    countries.add(trip)
    print(f"New country! Added {trip}")
print(f"Different countries now: {len(countries)}")