from data import data, line3, line4, line8
from helper import *
from display import *
import heapq

INTERCHANGE_TIME = 5

LINES = {
    "Line3": line3,
    "Line4": line4,
    "Line8": line8
}

def build_graph():
    graph = {}

    for stn in data:
        line = stn[0]
        station = stn[1]
        node = (line, station)

        if node not in graph:
            graph[node] = []

    for line_name, line_data in LINES.items():
        for i in range(len(line_data) - 1):
            current_station = line_data[i][1]
            next_station = line_data[i + 1][1]
            travel = int(line_data[i][3])

            node1 = (line_name, current_station)
            node2 = (line_name, next_station)

            graph[node1].append((node2, travel))
            graph[node2].append((node1, travel))

    station_lines = {}

    for stn in data:
        line = stn[0]
        station = stn[1]

        if station not in station_lines:
            station_lines[station] = []

        station_lines[station].append(line)

    for station, lines in station_lines.items():
        if len(lines) > 1:
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    node1 = (lines[i], station)
                    node2 = (lines[j], station)

                    graph[node1].append((node2, INTERCHANGE_TIME))
                    graph[node2].append((node1, INTERCHANGE_TIME))

    return graph

def dijkstra(graph, start_nodes, end_station):
    pq = []

    distances = {}
    previous = {}

    for node in graph:
        distances[node] = float('inf')
        previous[node] = None

    for start in start_nodes:
        distances[start] = 0
        heapq.heappush(pq, (0, start))

    visited = set()

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_node in visited:
            continue
        visited.add(current_node)

        current_station = current_node[1]
        if current_station == end_station:
            break

        for neighbour, weight in graph[current_node]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current_node

                heapq.heappush(pq, (new_distance, neighbour))

    best_end_node = None
    best_distance = float('inf')

    for node in distances:
        if node[1] == end_station:
            if distances[node] < best_distance:
                best_distance = distances[node]
                best_end_node = node

    return distances, previous, best_end_node

def reconstruct_path(previous, end_node):
    path = []
    current = end_node

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path

def get_path_travel_time(path):
    total = 0

    for i in range(len(path) - 1):
        current = path[i]
        nxt = path[i + 1]

        if current[1] == nxt[1]:
            total += INTERCHANGE_TIME
        else:
            line_data = LINES[current[0]]
            total += travel_time(line_data, current[1], nxt[1])

    return total

def get_path_distance(path):
    total = 0

    for i in range(len(path) - 1):
        current = path[i]
        nxt = path[i + 1]
        if current[1] == nxt[1]:
            continue
        line_data = LINES[current[0]]
        total += travel_dist(line_data, current[1], nxt[1])

    return total

def get_interchanges(path):
    interchanges = []

    for i in range(len(path) - 1):
        current = path[i]
        nxt = path[i + 1]

        if current[1] == nxt[1]:
            interchanges.append({
                "station": current[1],
                "from": current[0],
                "to": nxt[0]
            })

    return interchanges

def get_next_metro_time(current_time, station_name, line, reverse=False):
    start_minutes = 6 * 60
    now_minutes = str_to_min(current_time)

    if type(line) == str:
        line = LINES[line]

    if reverse:
        line_data = line[::-1]
    else:
        line_data = line[:]

    first_station = line_data[0][1]

    first_arrival = (
        start_minutes +
        travel_time(
            line_data,
            first_station,
            station_name
        )
    )

    if now_minutes < 360 or now_minutes > 1380:
        return None

    if now_minutes <= first_arrival:
        return min_to_str(first_arrival)

    t = first_arrival

    while t < now_minutes:
        if 480 <= t < 600 or 1020 <= t < 1140:
            freq = 4
        else:
            freq = 8

        t += freq

    return min_to_str(t)

def print_full_path(path):
    print()
    print(colour_text("BEST ROUTE:", "cyan"))
    print()

    for i in range(len(path)):
        line, station = path[i]

        print(colour_text(f"{i + 1}. {station} ({line})", "green"))

        if i < len(path) - 1:
            next_line, next_station = path[i + 1]

            if station == next_station:
                print(colour_text(f"   ↓ INTERCHANGE to {next_line}", "yellow"))

            else:
                print(colour_text("   ↓", "magenta"))

def journey_planner(current_time, current_station, final_station):
    if current_station == final_station:
        print(colour_text("You are already at your destination.", "green"))
        return

    graph = build_graph()

    start_nodes = []

    for stn in data:
        if stn[1] == current_station:
            start_nodes.append((stn[0], current_station))

    distances, previous, end_node = dijkstra(
        graph,
        start_nodes,
        final_station
    )

    if end_node is None:
        print(colour_text("No route found.", "red"))
        return

    path = reconstruct_path(previous, end_node)

    first_line = path[0][0]

    first_real_station = None

    for node in path[1:]:
        if node[1] != current_station:
            first_real_station = node[1]
            break

    reverse = detect_reverse(
        LINES[first_line],
        current_station,
        first_real_station
    )

    next_arrival = get_next_metro_time(
        current_time,
        current_station,
        first_line,
        reverse
    )

    if next_arrival is None:
        print(colour_text("Metro service unavailable currently.", "red"))
        return

    now_minutes = str_to_min(current_time)

    wait_time = str_to_min(next_arrival) - now_minutes

    if wait_time < 0:
        wait_time += 1440

    travel = get_path_travel_time(path)

    total_time = wait_time + travel

    arrival_time = min_to_str(now_minutes + total_time)

    distance = get_path_distance(path)

    fare = fare_calculator(distance)

    interchanges = get_interchanges(path)

    print()

    print(colour_text(f"Start Station: {current_station}", "magenta"))
    print(colour_text(f"Destination: {final_station}", "magenta"))
    print(colour_text(f"Next Metro: {next_arrival}", "green"))
    print(colour_text(f"Waiting Time: {wait_time} minutes", "green"))
    print(colour_text(f"Estimated Arrival: {arrival_time}", "green"))
    print(colour_text(f"Total Travel Time: {total_time} minutes", "green"))
    print(colour_text(f"Estimated Fare: ₹{fare}", "green"))
    print(colour_text(f"Number of Interchanges: {len(interchanges)}", "green"))

    print_full_path(path)

def CLI():
    print(colour_text("DMRC METRO ROUTE AND SCHEDULE SIMULATOR", "cyan"))

    while True:
        print()

        current_time = get_time()

        current_station = get_station(
            colour_text("Current Station: ", "blue")
        )

        final_station = get_station(
            colour_text("Destination Station: ", "blue")
        )

        print()

        print(colour_text("1) Plan Journey", "magenta"))
        print(colour_text("0) Exit", "magenta"))

        choice = input(colour_text("Choose an option: ", "blue"))

        if choice == "1":
            journey_planner(
                current_time,
                current_station,
                final_station
            )

        elif choice == "0":
            print(colour_text("Thanks for using the simulator.", "green"))
            break

        else:
            print(colour_text("Invalid option.", "red"))

# ----------- Main --------------------
CLI()