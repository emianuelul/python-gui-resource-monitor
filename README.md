# python-gui-resource-monitor

A simple real-time system resource monitor in Python.
Shows live CPU, memory, disk, and network usage with numbers and scrolling graphs.

Implemented so far: Phase 1 (data collection) and Phase 2 (GUI).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python app.py        # open the live GUI
python monitor.py    # print 5 sample readings to the terminal
```

## Files

- `monitor.py` — collects CPU/memory/disk/network samples and stores them in memory
- `app.py` — tkinter GUI with live statistics and graphs
