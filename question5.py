# Question 5 of Assignment
import math

def circle_area_coverage(radius_of_circle_1, radius_of_circle_2):
    # Validate that both radii are positive integers
    if not isinstance(radius_of_circle_1, int) or not isinstance(radius_of_circle_2, int):
        return "Both radii must be integers."
    if radius_of_circle_1 <= 0 or radius_of_circle_2 <= 0:
        return "Both radii must be positive."

    # Compute areas of both circles
    area_1 = math.pi * radius_of_circle_1 ** 2
    area_2 = math.pi * radius_of_circle_2 ** 2

    # Determine larger and smaller areas
    larger_area = max(area_1, area_2)
    smaller_area = min(area_1, area_2)

    # Calculate percentage coverage
    coverage_percentage = (smaller_area / larger_area) * 100

    return coverage_percentage

# Example
print(circle_area_coverage(3, 5))