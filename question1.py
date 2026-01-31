# Question 1 of Assignment

threshold = 100
product = 1
current_number = 1

# Keep multiplying until the product becomes greater than the threshold
while product <= threshold:
    current_number += 1          # move to the next number
    product *= current_number    # multiply product by that number

# At this point, product is greater than threshold,
# and current_number is the number that caused it to exceed threshold
print("Threshold:", threshold)
print("Final product (first > threshold):", product)
print("Integer that caused it to exceed:", current_number)
