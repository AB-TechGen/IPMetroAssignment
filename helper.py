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

    if start == end:
        return 0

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

    if start == end:
        return 0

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