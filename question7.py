# Question 7 of Assignment

def time_from_seconds(seconds_since_midnight):
    # Validate input
    if not isinstance(seconds_since_midnight, int) or seconds_since_midnight < 0 or seconds_since_midnight >= 86400:
        return "Invalid number of seconds."

    # Calculate hours, minutes, and seconds
    hours_24 = seconds_since_midnight // 3600
    remaining_seconds = seconds_since_midnight % 3600
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    # Determine AM or PM
    if hours_24 < 12:
        period = "AM"
    else:
        period = "PM"

    # Convert to 12-hour format
    hours_12 = hours_24 % 12
    if hours_12 == 0:
        hours_12 = 12

    return f"{hours_12} {minutes} {seconds} {period}"


# Example usage
print(time_from_seconds(19067))