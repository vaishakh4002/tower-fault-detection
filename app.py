# Network Tower Fault Detection System
# Monitors tower signals, detects faults, shows live dashboard

from flask import Flask, render_template, jsonify
from apscheduler.schedulers.background import BackgroundScheduler
import json
import os
from datetime import datetime

app = Flask(__name__)

# ── FAULT THRESHOLD ─────────────────────────────────────
RSSI_THRESHOLD = -85  # anything below this is a fault

# ── STORE FAULTS IN MEMORY ───────────────────────────────
fault_log = []

# ── READ TOWER DATA ──────────────────────────────────────
def read_towers():
    with open('towers.json', 'r') as f:
        data = json.load(f)
    return data['towers']

# ── CHECK FOR FAULTS ─────────────────────────────────────
def check_faults():
    towers = read_towers()
    for tower in towers:
        if tower['rssi_dbm'] < RSSI_THRESHOLD:
            fault = {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "tower_id": tower['id'],
                "location": tower['location'],
                "rssi_dbm": tower['rssi_dbm'],
                "snr_db": tower['snr_db'],
                "status": "FAULT"
            }
            # Add to log only if not already logged
            already_logged = any(
                f['tower_id'] == tower['id'] for f in fault_log
            )
            if not already_logged:
                fault_log.append(fault)
                print(f"⚠️  FAULT DETECTED: {tower['id']} at {tower['location']} — RSSI: {tower['rssi_dbm']} dBm")

# ── START SCHEDULER — checks every 30 seconds ────────────
scheduler = BackgroundScheduler()
scheduler.add_job(check_faults, 'interval', seconds=30)
scheduler.start()

# Run once immediately on startup
check_faults()

# ── ROUTES ───────────────────────────────────────────────
@app.route('/')
def dashboard():
    towers = read_towers()
    return render_template('index.html', towers=towers, faults=fault_log)

@app.route('/status')
def status():
    towers = read_towers()
    result = []
    for tower in towers:
        result.append({
            "tower_id": tower['id'],
            "location": tower['location'],
            "rssi_dbm": tower['rssi_dbm'],
            "status": "FAULT" if tower['rssi_dbm'] < RSSI_THRESHOLD else "OK"
        })
    return jsonify(result)

@app.route('/faults')
def faults():
    return jsonify(fault_log)

# ── RUN APP ──────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True)