# 📡 Network Tower Fault Detection System

A Python backend system that monitors network tower signal quality,
detects faults automatically and exposes a REST API.

## What it does
- Monitors 4 network towers in real time
- Detects signal faults when RSSI drops below -85 dBm threshold
- Logs fault time, tower ID, location and signal values
- Auto-refreshes dashboard every 30 seconds
- REST API endpoints for tower status and fault data

## REST API Endpoints
- GET /status — returns live status of all towers as JSON
- GET /faults — returns all detected faults as JSON

## Tech Stack
- Python 3.14
- Flask — backend web framework and REST API
- APScheduler — automated fault checking every 30 seconds
- Jinja2 — HTML dashboard templating
- JSON — tower data storage

## How to run
pip install flask apscheduler
python app.py
Open browser at http://127.0.0.1:5000

## Screenshots
![Dashboard](Screenshot1.png)
![Status API](Screenshot2.png)
![Faults API](Screenshot3.png)

## About
Built as part of ECE to IT transition portfolio.
Domain knowledge applied: RF signal thresholds, RSSI fault
detection, telecom tower monitoring from ECE background.