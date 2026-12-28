from mechanism import SpurGear
import csv
import math

# Create gear
gear = SpurGear(N=80, pd=32, agma=True, size=500)

# Export gear profile coordinates
with open("gear_profile.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # CSV column headings
    writer.writerow([
        "Point Number",
        "X Coordinate",
        "Y Coordinate",
        "Radial Distance",
        "Angle (Degrees)"
    ])

    # Extract and calculate coordinates
    for i, point in enumerate(gear.tooth_profile, start=1):
        x = point.real
        y = point.imag

        radius = math.sqrt(x**2 + y**2)
        angle = math.degrees(math.atan2(y, x))

        writer.writerow([i, x, y, radius, angle])

print("CSV file exported successfully!")
print("File name: gear_profile.csv")
print("Total points exported:", len(gear.tooth_profile))