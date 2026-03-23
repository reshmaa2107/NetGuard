import json
import os

def load_devices(filepath):
    """
    Load known devices from a JSON file.
    If the file doesn't exist, return an empty list.
    """
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_devices(filepath, devices):
    """
    Save the list of known devices to a JSON file.
    """
    with open(filepath, 'w') as f:
        json.dump(devices, f, indent=4)

def compare_devices(scanned_devices, known_devices):
    """
    Compare scanned devices with known devices based on MAC address.
    Returns a dictionary categorizing devices into 'known' and 'unknown'.
    """
    known_macs = {device.get('mac') for device in known_devices}
    
    known = []
    unknown = []
    
    for device in scanned_devices:
        if device.get('mac') in known_macs:
            # Find the known device name if we have it
            for kd in known_devices:
                if kd.get('mac') == device.get('mac'):
                    device['name'] = kd.get('name', 'Known Device')
                    break
            known.append(device)
        else:
            device['name'] = 'Unknown Device'
            unknown.append(device)
            
    return {"known": known, "unknown": unknown}
