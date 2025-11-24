from data import data, line3, line4, line8

# Helper Functions
def str_to_min(str1):
    minutes = int(str1[:2]) * 60 + int(str1[3:])
    return minutes


def min_to_str(minutes):
    h = minutes // 60
    if h > 23:
        h = h - 24
    m = minutes % 60
    return f'{h:02d}:{m:02d}'


def detect_reverse(line, start, end):
    '''
    Detects whether line should go in reverse or not
    '''
    reverse = False
    for stn in line:
        if stn[1] == start:
            break
        if stn[1] == end:
            reverse = True
            break

    return reverse


def travel_time(line, start, end): # Both stations should be on same line
    '''
    Calculate travel time for both stations on the same line
    '''
    time = 0
    count = False
    reverse = detect_reverse(line, start, end)

    if not reverse:
        for stn in line:
            if stn[1] == start:
                count = True
                time += int(stn[3])
            elif stn[1] == end:
                break
            elif count:
                #print(int(stn[3])) # Testing
                time += int(stn[3])
    else:
        reverse_line = line[::-1]
        for stn in reverse_line:
            if stn[1] == start:
                count = True
            elif stn[1] == end:
                time += int(stn[3])
                break
            elif count:
                time += int(stn[3])

    return time


def travel_dist(line, start, end): # Both stations should be on the same line
    '''
    Calculate travel distance between stations on the same line
    '''
    dist = 0
    count = False
    reverse = detect_reverse(line, start, end)

    if not reverse:
        for stn in line:
            if stn[1] == start:
                count = True
                dist += float(stn[6].strip())
            elif stn[1] == end:
                break
            elif count:
                dist += float(stn[6].strip())
    else:
        reverse_line = line[::-1]
        for stn in reverse_line:
            if stn[1] == start:
                count = True
            elif stn[1] == end:
                dist += float(stn[6].strip())
                break
            elif count:
                dist += float(stn[6].strip())

    return dist


def fare_calculator(dist):
    fare = float('inf')
    if 0 < dist <= 2:
        fare = 11
    elif dist <= 5:
        fare = 21
    elif dist <= 12:
        fare = 32
    elif dist <= 21:
        fare = 43
    elif dist <= 32:
        fare = 54
    else:
        fare = 64
    
    return fare


# Computational Functions
def smart_line_finder(current_station, final_station):
    lines = { # Converting Current & Final Line as string into actual line data
            'Line3':line3,
            'Line4':line4,
            'Line8':line8
        }
    curr_possible_lines = [stn[0] for stn in data if stn[1] == current_station]
    final_possible_lines = [stn[0] for stn in data if stn[1] == final_station]

    if current_station == final_station:
        return curr_possible_lines[0], curr_possible_lines[0]

    curr_not_interchange = (len(curr_possible_lines) == 1)
    final_not_interchange = (len(final_possible_lines) == 1)

    if curr_not_interchange and final_not_interchange:
        return curr_possible_lines[0], final_possible_lines[0]
    
    elif curr_not_interchange and not final_not_interchange:
        for line in final_possible_lines:
            if current_station in [stn[1] for stn in lines[line]]:
                final_line = line
                return curr_possible_lines[0], final_line
    
    elif not curr_not_interchange and final_not_interchange:
        for line in curr_possible_lines:
            if final_station in [stn[1] for stn in lines[line]]:
                curr_line = line
                return curr_line, final_possible_lines[0]
            
    else: # Both are interchanges
        common_lines = set(curr_possible_lines) & set(final_possible_lines)
        if common_lines: # Have common line(s)
            best_line = min(common_lines, key=lambda line_name: travel_time(lines[line_name], current_station, final_station))
            return best_line, best_line

        else: # No common line
            return curr_possible_lines[0], final_possible_lines[0]
            

def get_next_metro_time(current_time, station_name, line, reverse=False):
    start_minutes = 6 * 60 # 6:00 AM
    now_minutes = str_to_min(current_time) # Calc current time in minutes
    
    #line = line_finder(station_name) # Preparing line data
    if type(line) == str:
        lines = { # Converting Current & Final Line as string into actual line data
                'Line3':line3,
                'Line4':line4,
                'Line8':line8
            }
        line = lines[line]

    if reverse: 
        line_data = line[::-1]
    else:
        line_data = line[::]

    first_arrival = start_minutes # Calc first arrival for given station
    first_stn_of_line = line_data[0][1]
    first_arrival_diff = travel_time(line, first_stn_of_line, station_name)
    first_arrival += first_arrival_diff

    if now_minutes < 360 or (1380 + first_arrival_diff) < now_minutes: # Deny access before 6AM and after 11PM
        print('No service available right now')
        now_minutes = 0

    if now_minutes <= first_arrival: # if first arrival is after given time, then first train is quickest to reach
        return min_to_str(first_arrival)
    
    else: # if given time is after first arrival, then we calculate
        t = first_arrival
        while t < now_minutes:
            if (480 + first_arrival_diff) <= t < (600 + first_arrival_diff) or (1020 + first_arrival_diff) <= t < (1140 + first_arrival_diff): # Calc frequency acc to peak hours
                freq = 4
            else:
                freq = 8

            t += freq

        next_arrival = t

        return min_to_str(next_arrival)


def journey_planner(current_time, current_station, final_station, isNext=False): 
    curr_line, final_line = smart_line_finder(current_station, final_station)

    lines = { # Converting Current & Final Line as string into actual line data
            'Line3':line3,
            'Line4':line4,
            'Line8':line8
        }

    print(colour_text(f'Start at {current_station} ({curr_line})', 'magenta'))

    if curr_line == final_line: # No Interchange (Same line)
        line_data = lines[curr_line]
        reverse = detect_reverse(line_data, current_station, final_station)
        next_arrival = get_next_metro_time(current_time, current_station, line_data, reverse) 
        # Next metro at current station
        now_minutes = str_to_min(current_time)
        wait_time = str_to_min(next_arrival) - now_minutes
        if wait_time < 0:
            minutes_to_midnight = 1440 - now_minutes
            wait_time = str_to_min(next_arrival) + minutes_to_midnight
        print(colour_text(f'Wait for {wait_time} minutes. Next metro will arrive at {next_arrival}', 'magenta'))
        if isNext: # Acts like get_next_metro_time()
            return 
        print(colour_text('Stay on the same line. No interchange', 'green'))

        time = travel_time(line_data, current_station, final_station)
        fare = fare_calculator(travel_dist(line_data, current_station, final_station))
        print(colour_text(f'Estimated arrival time at {final_station} is {min_to_str(str_to_min(next_arrival) + time)}', 'magenta'))
        print(colour_text(f'Total Travel Time is {wait_time + time}', 'magenta'))
        print(colour_text(f'Your estimated fare is {fare}', 'green'))


    else: # Interchange
        interchange_stns = [stn[1] for stn in data if stn[4] == 'Yes'] # list of all possible interchanges
        best_time = float('inf')
        best_interchange = None
        interchange_time = 5

        for interchange in interchange_stns: # Reqd interchange must exist on both curr_line and final_line
            curr_line_has = any(stn[1] == interchange for stn in lines[curr_line])
            final_line_has = any(stn[1] == interchange for stn in lines[final_line])

            if not (curr_line_has and final_line_has):
                continue

            t1 = travel_time(lines[curr_line], current_station, interchange) # Curr Stn -> Interchange
            t2 = travel_time(lines[final_line], interchange, final_station) # Interchange -> Final Stn
            
            total_time = t1 + t2
            if total_time < best_time:
                best_time = total_time
                best_interchange = interchange

        reverse_first_leg = detect_reverse(lines[curr_line], current_station, best_interchange)
        next_arrival = get_next_metro_time(current_time, current_station, lines[curr_line], reverse_first_leg)
        now_minutes = str_to_min(current_time)
        wait_time = str_to_min(next_arrival) - now_minutes
        if wait_time < 0:
            minutes_to_midnight = 1440 - now_minutes
            wait_time = str_to_min(next_arrival) + minutes_to_midnight
        print(colour_text(f'Wait for {wait_time} minutes. Next metro will arrive at {next_arrival}', 'magenta'))
        if isNext: # Acts like get_next_metro_time()
            return
        print(colour_text(f'You will have to take 1 interchange at {best_interchange} for switching to {final_line}', 'green'))

        arrival_at_ic = now_minutes + wait_time + travel_time(lines[curr_line], current_station, best_interchange)
        print(colour_text(f'Estimated arrival time at {best_interchange} is {min_to_str(arrival_at_ic)}', 'magenta'))

        reverse_second_leg = detect_reverse(lines[final_line], best_interchange, final_station)
        next_board_from_ic = get_next_metro_time(min_to_str(arrival_at_ic + interchange_time), best_interchange, lines[final_line], reverse_second_leg)
        second_wait_time = str_to_min(next_board_from_ic) - (arrival_at_ic + interchange_time)
        if second_wait_time < 0:
            minutes_to_midnight2 = 1440 - (arrival_at_ic + interchange_time)
            second_wait_time = str_to_min(next_board_from_ic) + minutes_to_midnight2
        print(colour_text(f'After interchange, next metro on {final_line} will depart at {next_board_from_ic}', 'magenta'))

        arrival_at_final_stn = str_to_min(next_board_from_ic) + travel_time(lines[final_line], best_interchange, final_station)
        print(colour_text(f'Estimated arrival time at {final_station} is {min_to_str(arrival_at_final_stn)}', 'magenta'))

        print(colour_text(f'Total Travel Time is {wait_time + travel_time(lines[curr_line], current_station, best_interchange) + interchange_time + second_wait_time + travel_time(lines[final_line], best_interchange, final_station)}', 'magenta'))
        d1 = travel_dist(lines[curr_line], current_station, best_interchange)
        d2 = travel_dist(lines[final_line], best_interchange, final_station)
        fare = fare_calculator(d1 + d2)
        print(colour_text(f'Your estimated fare is {fare}', 'green'))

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


def CLI():
    current_time = get_time()
    current_station = get_station(colour_text('Current Station: ', 'blue'))
    final_station = get_station(colour_text('Final Station: ', 'blue'))

    print(colour_text('''Which feature do you want to use today:
          0) Exit
          1) Next Metro Arrival Calculator
          2) Journey Planner
''', 'magenta'))
    
    while True:
        feature = input(colour_text('Press the number corresponding to the feature you want to use: ', 'blue'))
        if feature == '1':
            journey_planner(current_time, current_station, final_station, True)
        elif feature == '2':
            journey_planner(current_time, current_station, final_station)
        elif feature == '0':
            print(colour_text('Thanks for using the DMRC Metro Route and Schedule Simulator', 'green'))
            break
        else:
            print(colour_text("Please enter 0, 1 or 2", 'orange'))
            continue


# Testing and Main Code
def _test():
    try:
        #journey_planner('08:30', 'Dwarka Mor', 'Okhla Nsic') 
        #journey_planner('08:07', 'Janakpuri West', 'Botanical Garden')
        pass
        #print(smart_line_finder('Janakpuri West', 'Janakpuri East'))

    except AssertionError:
        print("AssertionError in one of the testcases")


#_test() # Testing
CLI()