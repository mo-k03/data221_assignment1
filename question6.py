# Question 6 of Assignment

def distribution_analysis(number_list):
    # Dictionary to store the final percentages
    result_dictionary = {}

    total_count = len(number_list)

    # Get unique values and sort them
    unique_values = sorted(set(number_list))

    for value in unique_values:
        # Count how many elements are less than or equal to the current value
        count_less_equal = 0

        for number in number_list:
            if number <= value:
                count_less_equal += 1

        # Calculate percentage
        percentage = (count_less_equal / total_count) * 100
        result_dictionary[value] = percentage

    return result_dictionary

# Example usage
numbers = [3, 1, 2, 3, 4, 2]
print(distribution_analysis(numbers))