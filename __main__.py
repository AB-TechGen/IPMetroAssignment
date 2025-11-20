from data import data, line3, line4, line8

def str_to_min(str1):
    minutes = int(str1[:2]) * 60 + int(str1[3:])
    return minutes


def min_to_str(minutes):
    h = minutes // 60
    m = minutes % 60
    return f'{h:02d}:{m:02d}'


def get_next_metro_time(current_time, station_name):
    start_minutes = 6 * 60 # 6:00 AM
    now_minutes = str_to_min(current_time) # Calc current time in minutes


    if now_minutes < 360 or 1380 <= now_minutes: # Deny access before 6AM and after 11PM
        return 'No service available'


    first_arrival = start_minutes # Calc first arrival for given station
    first_arrival_diff = 0
    for line in data:
        if line[1] == station_name:
            break
        else:
            first_arrival_diff += int(line[3])

    first_arrival += first_arrival_diff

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


def journey_planner(current_time, current_station, final_station):
    for stn in data:
        if stn[1] == current_station:
            curr_line = stn[0]
        
        elif stn[1] == final_station:
            final_line = stn[0]

    #print(curr_line, final_line) # Testing

    next_arrival = get_next_metro_time(current_time, current_station)
    print(f'Next metro will arrive at {next_arrival}')

    if curr_line == final_line: # No Interchange
        print('Stay on the same line. No interchange')
        
        lines = {
            'Line3':line3,
            'Line4':line4,
            'Line8':line8
        }

        line = lines[curr_line]

        time = 0
        count = False
        for stn in line:
            if stn[1] == current_station:
                count = True
                time += int(stn[3])
            elif stn[1] == final_station:
                break
            elif count:
                #print(int(stn[3])) # Testing
                time += int(stn[3])
                

        print(f'Estimated arrival time at destination is {min_to_str(str_to_min(next_arrival) + time)}')

        


def _test():
    try:
        # Testing the peak, off-peak metro frequency
        assert get_next_metro_time('08:03', 'Dwarka Sector 12') == '08:07'
        assert get_next_metro_time('08:00', 'Dwarka Sector 12') == '08:07'
        assert get_next_metro_time('08:29', 'Dwarka Sector 12') == '08:31'
        assert get_next_metro_time('10:24', 'Dwarka Sector 12') == '10:27'
        assert get_next_metro_time('10:33', 'Dwarka Sector 12') == '10:39'

        journey_planner('10:23', 'Dwarka Sector 21', 'Dwarka Sector 12') # No Interchange

        print('Testcases completed successfully')

    except AssertionError:
        print("AssertionError in one of the testcases")


_test() # Testing

    

    

    
