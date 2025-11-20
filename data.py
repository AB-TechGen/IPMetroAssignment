with open('metro_data.txt', 'r+') as file:
    lines = file.readlines()
    #print(lines) # Testing
    data = []
    line3 = [] # Main Blue Line
    line4 = []
    line8 = [] # Magenta Line
    for station in lines:
        station = station.split(',')
        #print(station) # Testing
        data.append(station)
        
        if station[0] == 'Line3':
            line3.append(station)
        elif station[0] == 'Line4':
            line4.append(station)
        elif station[0] == 'Line8':
            line8.append(station)


    '''
    Format for each data entry
    [MetroLine, StationName, NextStation, TravelTime(to next station), IsInterchange]
    '''