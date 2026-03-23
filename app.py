from flask import Flask, render_template, request, jsonify
from scanner import scan_network
from utils import load_devices, save_devices, compare_devices
import os

app = Flask(__name__)
DATA_FILE = "known_devices.json"

@app.route('/')
def index():
    """Render the main dashboard."""
    return render_template('index.html')

@app.route('/api/scan')
def api_scan():
    """Endpoint to run network scan and return categorized results."""
    # Run the network scan
    scanned_devices = scan_network("192.168.1.0/24")
    
    # Load known devices from JSON
    known_devices = load_devices(DATA_FILE)
    
    # Categorize into known and unknown
    results = compare_devices(scanned_devices, known_devices)
    
    return jsonify(results)

@app.route('/api/trust', methods=['POST'])
def api_trust():
    """Endpoint to mark a new MAC address as trusted."""
    data = request.json
    mac = data.get('mac')
    ip = data.get('ip')
    name = data.get('name', 'Trusted Device')
    
    if not mac or not ip:
        return jsonify({"success": False, "error": "MAC and IP are required"}), 400
        
    known_devices = load_devices(DATA_FILE)
    
    # Check if already trusted
    if any(d.get('mac') == mac for d in known_devices):
        return jsonify({"success": True, "message": "Device already trusted"}), 200
        
    # Add to trusted list
    known_devices.append({
        "mac": mac,
        "ip": ip,
        "name": name
    })
    
    save_devices(DATA_FILE, known_devices)
    return jsonify({"success": True})

if __name__ == '__main__':
    # Ensure known_devices.json exists initially
    if not os.path.exists(DATA_FILE):
        save_devices(DATA_FILE, [])
        
    app.run(debug=True, host='0.0.0.0', port=5000)
