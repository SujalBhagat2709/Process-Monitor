# Process Monitor

## Overview

Process Monitor is a Python command-line application that monitors running system processes. It displays CPU and memory usage, identifies resource-intensive processes, allows process searching, and generates a summary of the system's current process activity.

---

## Features

- Refresh Running Process List
- View Running Processes
- Search Process by Name
- Detect High CPU Usage Processes
- Detect High Memory Usage Processes
- System Process Summary
- Interactive Menu

---

## Project Structure

process-monitor/

├── process_monitor.py
├── process_monitor_studio.py
├── README.md
└── .gitignore

---

## Requirements

- Python 3.x
- psutil

Install dependency:

```bash
pip install psutil
```

---

## Run

```bash
python process_monitor_studio.py
```

---

## Applications

- System Monitoring
- Performance Analysis
- Resource Usage Tracking
- Troubleshooting High CPU Usage
- Troubleshooting High Memory Usage
- Learning Operating System Concepts

---

## Future Improvements

- Kill Process
- Export Report to CSV
- Live Auto Refresh
- CPU Usage Graph
- Memory Usage Graph
- Process Sorting
- Background Monitoring
- Tkinter GUI
- FastAPI REST API
- Email Alert for High CPU Usage

---

## License

MIT License