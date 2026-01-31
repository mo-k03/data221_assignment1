# Question 8 of Assignment

import pandas as pd

# Create the initial DataFrame
data = {
    "A": [1, 2, 2, 1],
    "B": [3.1, 4.2, 1.5, 6.3],
    "C": [800, 150, 400, 210]
}

data_frame = pd.DataFrame(data)

# Add a new column derived from existing columns
# Example: multiply columns A and B
data_frame["AxB"] = data_frame["A"] * data_frame["B"]

print(data_frame)