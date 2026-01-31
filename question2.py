# Question 2 of Assignment

def string_info_dictionary(string_list):
    # Dictionary to store the final results
    result_dictionary = {}

    for word in string_list:
        # Get the length of the string
        string_length = len(word)

        # Check if the length is even or odd
        if string_length % 2 == 0:
            parity = "even"
        else:
            parity = "odd"

        # Store length and parity in a nested dictionary
        result_dictionary[word] = {
            "length": string_length,
            "parity": parity
        }

    return result_dictionary


# Example usage
words = ["data", "science"]
print(string_info_dictionary(words))