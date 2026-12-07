
print("=" * 45)
print("       SPACE MISSION CALCULATOR")
print("=" * 45)

print("\nCalculate spacecraft travel duration!\n")

try:
    distance = float(input("Enter distance (in km): "))
    speed = float(input("Enter spacecraft speed (km/hour): "))

    if distance <= 0 or speed <= 0:
        print("\nError: Distance and speed must be positive!")

    else:
        travel_time = distance / speed

        days = int(travel_time // 24)
        hours = travel_time % 24

        print("\n" + "=" * 45)
        print("              MISSION RESULT")
        print("=" * 45)

        print(f"Distance       : {distance:,.2f} km")
        print(f"Spacecraft speed: {speed:,.2f} km/hour")
        print(f"Total time     : {travel_time:.2f} hours")
        print(f"Travel duration: {days} days and {hours:.2f} hours")

        print("=" * 45)
        print("       MISSION CALCULATION COMPLETE!")
        print("=" * 45)

except ValueError:
    print("\nError: Please enter valid numerical values.")
