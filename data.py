with open('metro_data.txt', 'r+') as file:
    lines = file.readlines()
    #print(lines) # Testing
    data = []
    for line in lines:
        line = line.split(',')
        data.append(line)

    '''
    Format for each data entry
    [MetroLine, StationName, NextStation, TravelTime(to next station), IsInterchange]
    '''