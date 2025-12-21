import csv
from datetime import datetime

DEGREE_SYMBOL = u"\N{DEGREE SIGN}C"


def format_temperature(temp):
    """Takes a temperature and returns it in string format with the degrees
        and Celcius symbols.

    Args:
        temp: A string representing a temperature.
    Returns:
        A string contain the temperature and "degrees Celcius."
    """
    return f"{temp}{DEGREE_SYMBOL}"


def convert_date(iso_string):
    """Converts and ISO formatted date into a human-readable format.

    Args:
        iso_string: An ISO date string.
    Returns:
        A date formatted like: Weekday Date Month Year e.g. Tuesday 06 July 2021
    """
    result = datetime.fromisoformat(iso_string)
    return result.strftime("%A %d %B %Y") 
    pass 


def convert_f_to_c(temp_in_fahrenheit):
    """Converts a temperature from Fahrenheit to Celcius.

    Args:
        temp_in_fahrenheit: float representing a temperature.
    Returns:
        A float representing a temperature in degrees Celcius, rounded to 1 decimal place.
    """
    celsius = (float(temp_in_fahrenheit) - 32) * 5/9
    return float((round(celsius,1)))
    
    


def calculate_mean(weather_data):
    """Calculates the mean value from a list of numbers.

    Args:
        weather_data: a list of numbers.
    Returns:
        A float representing the mean value.
    """
    # list = weather_data
    # average = sum(weather_data) / len(weather_data)
    # return float(average)
    numeric_values = [float(x) for x in weather_data]

    return sum(numeric_values) / len(numeric_values)

def load_data_from_csv(csv_file):
    """Reads a csv file and stores the data in a list.

    Args:
        csv_file: a string representing the file path to a csv file.
    Returns:
        A list of lists, where each sublist is a (non-empty) line in the csv file.
    """
    import csv 

    data = []
    with open(csv_file, newline='') as f:
        reader = csv.reader(f)

        next(reader)

        for row in reader:
            if any(cell.strip() for cell in row):
                processed_row = [row[0]] + [int(cell) for cell in row[1:]]
                data.append(processed_row)
    
    return data


def find_min(weather_data):
    """Calculates the minimum value in a list of numbers.

    Args:
        weather_data: A list of numbers.
    Returns:
        The minimum value and it's position in the list. (In case of multiple matches, return the index of the *last* example in the list.)
    """
    if not weather_data:
        return ()
    
    min_value = float(weather_data[0])
    min_index = 0

    for i, value in enumerate(weather_data):
        value = float(value)
        if value <= min_value:
            min_value = value
            min_index = i

    return min_value, min_index


def find_max(weather_data):
    """Calculates the maximum value in a list of numbers.

    Args:
        weather_data: A list of numbers.
    Returns:
        The maximum value and it's position in the list. (In case of multiple matches, return the index of the *last* example in the list.)
    """
    if not weather_data:
        return ()
    
    max_value = float(weather_data[0])
    max_index = 0

    for i, value in enumerate(weather_data):
        value = float(value)
        if value >= max_value:
            max_value = value
            max_index = i 

    return max_value, max_index


def generate_summary(weather_data):
    """Outputs a summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
    if not weather_data:
        return "No weather data available. \n"
    
    num_days = len(weather_data)
    
    min_temps_c = [(float(row[1]) - 32) * 5/9 for row in weather_data]
    max_temps_c = [(float(row[2]) - 32) * 5/9 for row in weather_data]

    min_value, min_index = find_min(min_temps_c)
    max_value, max_index = find_max(max_temps_c)

    min_date = datetime.fromisoformat(weather_data[min_index][0])
    max_date = datetime.fromisoformat(weather_data[max_index][0])

    min_date_str = min_date.strftime("%A %d %B %Y")
    max_date_str = max_date.strftime("%A %d %B %Y")


    avg_min = sum(min_temps_c) / num_days
    avg_max = sum(max_temps_c) / num_days

    summary = (
        f"{num_days} Day Overview\n"
        f"  The lowest temperature will be {min_value:.1f}°C, and will occur on {min_date_str}.\n"
        f"  The highest temperature will be {max_value:.1f}°C, and will occur on {max_date_str}.\n"
        f"  The average low this week is {avg_min:.1f}°C.\n"
        f"  The average high this week is {avg_max:.1f}°C.\n"
    )

    return summary 

def generate_daily_summary(weather_data):
    """Outputs a daily summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
    
    summary = ""
    for entry in weather_data:
        date_formatted = convert_date(entry[0])
        min_c = convert_f_to_c(entry[1])
        max_c = convert_f_to_c(entry[2])
        summary += f"---- {date_formatted} ----\n"
        summary += f"  Minimum Temperature: {format_temperature(min_c)}\n"
        summary += f"  Maximum Temperature: {format_temperature(max_c)}\n\n"
    return summary
    
