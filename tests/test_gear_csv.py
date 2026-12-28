import csv
import math

with open("gear_profile.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    rows = list(reader)

# Test 1: Verify column headings
assert header == [
    "Point Number",
    "X Coordinate",
    "Y Coordinate",
    "Radial Distance",
    "Angle (Degrees)"
]
print("Test 1 Passed: Correct column headings")

# Test 2: Verify number of points
assert len(rows) == 1498
print("Test 2 Passed: All 1498 points exported")

# Test 3: Verify number of columns
assert all(len(row) == 5 for row in rows)
print("Test 3 Passed: All rows have 5 columns")

# Test 4: Verify radial distance
for row in rows:
    x = float(row[1])
    y = float(row[2])
    radius = float(row[3])

    assert math.isclose(
        radius, math.hypot(x, y), rel_tol=1e-9
    )

print("Test 4 Passed: Radial distances correct")

# Test 5: Verify angular position
for row in rows:
    x = float(row[1])
    y = float(row[2])
    angle = float(row[4])

    assert math.isclose(
        angle,
        math.degrees(math.atan2(y, x)),
        rel_tol=1e-9
    )

print("Test 5 Passed: Angular positions correct")

print("All tests passed successfully!")