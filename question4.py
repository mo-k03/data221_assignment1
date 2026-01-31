# Question 4 of Assignment

from random import random

# Generate a list of random values between 0 and 1
values = [random() for i in range(20)]

# Generate a random comparison value
x = random()

# Sort the list
sorted_values = sorted(values)

# Find indices where value is greater than or equal to x
matching_indices = []

for index, value in enumerate(sorted_values):
    if value >= x:
        matching_indices.append(index)

print("Sorted values:", sorted_values)
print("x:", x)

# Print the first matching index if one exists
if matching_indices:
    print("First index where value >= x:", matching_indices[0])
else:
    print("No values are greater than or equal to x")