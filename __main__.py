from data import data

def get_next_metro_time(current_time, station_name):
    start_minutes = 6 * 60 # 6:00 AM
    now_minutes = int(current_time[:2]) * 60 + int(current_time[3:]) # Calc current time in minutes


    if now_minutes < 360 or 1380 <= now_minutes: # Deny access before 6AM and after 11PM
        return 'No service available'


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
        t = first_arrival
        while t < now_minutes:
            if 476 <= t < 596 or 1016 <= t < 1136: # Calc frequency acc to peak hours
                freq = 4
            else:
                freq = 8

            t += freq

        next_arrival = t

        h = next_arrival // 60
        m = next_arrival % 60
        return f"{h:02d}:{m:02d}"


def _test():
    print(get_next_metro_time('08:03', 'Dwarka Sector 11'))
    print(get_next_metro_time('08:00', 'Dwarka Sector 11'))

_test()

    

    

    
