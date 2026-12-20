readings = [45, 82, 91, 30, 77, 85, 60, 95, 55]
threshold = 80

high = [r for r in readings if r > threshold]

print(f"Readings: {readings}")
print(f"{len(high)} readings above {threshold}%: {high}")
print(f"Highest: {max(readings)}%")
print(f"Average: {sum(readings) / len(readings):.1f}%")