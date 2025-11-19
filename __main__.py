from data import data

def get_next_metro_time(current_time, station_name):
    start_minutes = 6 * 60 # 6:00 AM
    now_minutes = int(current_time[:2]) * 60 + int(current_time[3:]) # Calc current time in minutes


    if now_minutes < 360 or 1380 <= now_minutes: # Deny access before 6AM and after 11PM
        return 'No service available'


    if 480 <= now_minutes < 600 or 1020 <= now_minutes < 1140: # Calc frequency acc to peak hours
        freq = 4
    else:
        freq = 8


    first_arrival = start_minutes # Calc first arrival for given station
    for line in data:
        if line[1] == station_name:
            break
        else:
            first_arrival += int(line[3])


    if now_minutes <= first_arrival: # if first arrival is after given time, then first train is quickest to reach
        h = first_arrival // 60
        m = first_arrival % 60
        return f'{h:02d}:{m:02d}'
    
    else: # if given time is after first arrival, then we calculate
        first_arrival = first_arrival
        diff = now_minutes - first_arrival
        k = diff // freq + 1
        next_arrival = first_arrival + k * freq

        h = next_arrival // 60
        m = next_arrival % 60
        return f"{h:02d}:{m:02d}"


def _test():
    print(get_next_metro_time('06:17', 'Dwarka'))

_test()

    

    

    
