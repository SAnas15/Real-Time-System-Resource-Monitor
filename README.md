# Real Time System Resource Monitor

A Windows desktop app, written in Python, that shows system resource usage and running processes in real time.

5th semester project, team of two.

## Features
- Live system resource collection
- Process list
- Graphical interface with live charts
- Usage alerts
- CSV logging
- Error handling

## Requirements
- Windows
- Python 3
- psutil (system data), matplotlib (charts), Tkinter (GUI, bundled with Python)

## Setup
```bash
git clone <repository-url>
cd <project-folder>
python -m venv venv
venv\Scripts\activate
pip install psutil matplotlib
```

## Run
```bash
python main.py
```

## How It Works
```mermaid
flowchart TD
    A[Start] --> B[Collect system and process data]
    B --> C[Update GUI and charts]
    C --> D{Threshold crossed?}
    D -- Yes --> E[Show alert]
    D -- No --> F[Log to CSV]
    E --> F
    F --> G[Wait for refresh interval]
    G --> B
```

## Algorithm
1. Start the GUI.
2. Read resource and process data.
3. Update the display and charts.
4. Compare usage with alert thresholds.
5. Save readings to CSV.
6. Repeat until the window is closed.

## Applications
- Finding processes that use too many resources
- Tracking system performance over time
- Learning operating system concepts
