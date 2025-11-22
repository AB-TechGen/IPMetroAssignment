# DMRC Metro Route and Schedule Simulator

A Python-based project that calculates the fastest route between two Delhi Metro stations, including line detection, interchanges, and estimated travel time. Designed for beginners learning Python logic and CLI-based applications.

---

## Features

* Determines next arriving metro according to station and current time
* Identifies interchange stations (if any)
* Calculates shortest path using your station data
* Estimates total travel time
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
journey_planner/
│── data.py                # Contains station/line data
│── journey_planner.py     # Main route logic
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

## License

MIT License

---
