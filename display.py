from data import data, line3, line4, line8
# Display and User Interaction Functions
def get_time():
    while True:
        time_input = input(colour_text("Enter time (HH:MM): ", 'blue')).strip()

        if time_input.count(":") != 1: # Ensuring exactly one colon exists in input
            print(colour_text("Invalid format- Use HH:MM (e.g., 08:07).", 'red'))
            continue

        h, m = time_input.split(":")
        try: # Convert hours and minutes from string to integers
            h, m = int(h), int(m)
        except: # If hours and minutes are not given as numbers, ask for another input
            print(colour_text('Hours and minutes should be numbers', 'red'))
            continue

        if not ((0 <= h <= 23) and (0 <= m <= 59)): # Validate hour and minute ranges
            print(colour_text("Hours must be between 00 and 23 and Minutes must be between 00 and 59.", 'red'))
            continue

        return f"{h:02d}:{m:02d}"


def get_station(input_statement): # Input statement should be a string
    while True:
        station_name = input(input_statement)
        for stn in data:
            if stn[1].lower() == station_name.lower():
                return station_name.title()
        else:
            print(colour_text("Enter a station that's on either Blue or Magenta line in DMRC", 'red'))
        

def colour_text(text, colour="reset"):
    colours = { # ANSI colour codes
        "black": "\033[30m",
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "white": "\033[37m",
        "orange": "\033[38;5;208m",
        "reset": "\033[0m"
    }

    colour = colour.lower()
    colour_code = colours[colour]
    return f"{colour_code}{text}{colours['reset']}"


