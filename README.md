# DMRC Metro Route and Schedule Simulator

A Python-based project that calculates the fastest route between two Delhi Metro stations, including line detection, interchanges, and estimated travel time. Designed for beginners learning Python logic and CLI-based applications.

---

## Features

* Determines next arriving metro according to station and current time
* Considers peak and off-peak frequency
* Identifies interchange stations (if any)
* Calculates shortest path using your station data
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
Enter current station: Rajiv Chowk
Enter destination station: Huda City Centre
Fastest Route: Rajiv Chowk → Yellow Line → Huda City Centre
Estimated Travel Time: 32 minutes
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

---

## Data Sources

(DMRC Website)[https://delhimetrorail.com]
(Blue Line)[https://delhimetrorail.com/line/LN3]
(Blue Line Extention)[https://delhimetrorail.com/line/LN4]
(Magenta Line)[https://delhimetrorail.com/line/LN8]
(Delhi Metro Map)[https://delhimetrorail.com/network_map]

---

## License

MIT License

---
