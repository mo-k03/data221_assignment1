# Question 3 of Assignment
def compute_power(base, exponent):
    # Compute x raised to the power y
    return base ** exponent


pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]

# List to store valid results
results = []

for base, exponent in pairs:
    if exponent < 0:    # Skip pairs with a negative exponent
        continue

    result = compute_power(base, exponent)
    results.append(result)
print(results)