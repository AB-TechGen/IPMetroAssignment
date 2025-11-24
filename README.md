# DMRC Metro Route and Schedule Simulator

A Python-based project that calculates the fastest route between two Delhi Metro stations, including line detection, interchanges, and estimated travel time. Designed for beginners learning Python logic and CLI-based applications.

---

## Features

* Determines next arriving metro according to station and current time
* Considers peak and off-peak frequency
* Has extended support for off-metro hour calculations
* Calculates shortest path using your station data
* Identifies interchange stations (if any) in your path and where to change
* Identifies most efficient line if both starting and ending stations are interchanges
* Estimates total travel time 
* Includes estimated fare calculation
* Simple terminal-based input/output

---

## Installation

1. Ensure you have **Python 3** installed.
2. Download or clone this project:

   ```bash
   git clone https://github.com/your-username/dmrc-journey-planner.git
   ```
3. No dependencies required as the project uses only in-built Python features

---

## Usage

Run the main script:

```bash
python journey_planner.py
```

Example interaction:

```
Enter time (HH:MM): 8:07
Current Station: janakpuri west
Final Station: botanical garden
Which feature do you want to use today:
          0. Exit
          1. Next Metro Arrival Calculator
          2. Journey Planner

Press the number corresponding to the feature you want to use: 2
Start at Janakpuri West (Line8)
Wait for 3 minutes. Next metro will arrive at 08:10
Stay on the same line. No interchange
Estimated arrival time at Botanical Garden is 09:14
Total Travel Time is 67
Press the number corresponding to the feature you want to use: 0
Thanks for using the DMRC Metro Route and Schedule Simulator
```

---

## Project Structure

```
IPMetroAssignment/
│── __main__.py            # Main route logic
│── data.py                # Computes station and line data from text file
│── metro_data.txt         # Contains entire metro data
│── README.md              # Project documentation

```

---

## How It Works

* The program loops through a dataset of stations
* Identifies the line of the starting and ending station
* Checks if an interchange is needed
* Applies your custom interchange logic and travel time rules
* Prints a clean route summary

---

## Assumptions

* Considers the stretch from Yamuna Bank to Vaishali as separate metro line (as per DMRC)
DMRC Considers Blue Line Extension (Yamuna Bank -> Vaishali) as Line 4 and the other stations of the main Blue Line as Line 3

* Considers Yamuna Bank as an interchange station
* Considers that there are sufficient metros for consistently supplying at required frequency
* Considers you are on the correct side of the interchange according to the final station

---

## Data Sources

* (DMRC Website)[https://delhimetrorail.com]
* (Blue Line)[https://delhimetrorail.com/line/LN3]
* (Blue Line Extention)[https://delhimetrorail.com/line/LN4]
* (Magenta Line)[https://delhimetrorail.com/line/LN8]
* (Delhi Metro Map)[https://delhimetrorail.com/network_map]
* (DMRC Fare Calc)[https://delhimetrorail.com/fare]

---

## License

MIT License

---
