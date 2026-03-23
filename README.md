# NetGuard: Simple Network Intrusion Alert System

NetGuard is a beginner-friendly Python web application that scans your local network, detects connected devices, and alerts you about any unknown or suspicious devices. It uses Flask for the backend, Scapy (or standard ARP as a fallback) for network scanning, and a clean HTML/CSS dashboard for the frontend.

## Features
- **Network Scanning**: Automatically detects active devices on your local network.
- **Intrusion Alert**: Highlights new (unknown) devices and shows an alert.
- **Device Trusting**: Allows you to save recognized devices to a known list.
- **Auto-Refresh**: Optionally refresh the scan every 30 seconds.

## Project Structure
- `app.py`: Main Flask server and API routes.
- `scanner.py`: Handles network scanning via Scapy or `arp -a`.
- `utils.py`: Helper functions to save and compare known devices.
- `known_devices.json`: Database file storing trusted MAC addresses.
- `templates/index.html`: The web interface.

## Step-by-Step Setup Instructions
1. **Install Python**: Ensure Python 3.x is installed on your system.
2. **Install Dependencies**: Open a terminal/command prompt and run:
   ```bash
   pip install flask scapy
   ```
3. **Download Npcap (Windows Only)**: Scapy relies on Npcap to capture packets on Windows. Download and install it from [https://npcap.com/](https://npcap.com/) (Make sure to check "Install Npcap in WinPcap API-compatible Mode" during installation).

## How to Run the Project
1. Open a terminal and navigate to the project folder (`d:\NetGuard`).
2. Run the application (requires Administrator privileges if you want Scapy to work perfectly):
   ```bash
   python app.py
   ```
3. Open your web browser and go to: `http://localhost:5000`
4. Click the **Scan Network** button to detect devices!

## Common Errors & Fixes
- **Error: "Scapy scan failed / Npcap not found"**
  - **Fix**: Install Npcap from npcap.com and run the terminal as Administrator. The app will automatically fallback to a standard `arp -a` scan if it's missing, so it will still work!
- **Error: "Port 5000 is already in use"**
  - **Fix**: Open `app.py` and change `port=5000` to `port=5001`.
- **Error: "arp -a fallback failed"**
  - **Fix**: Ensure your computer is connected to a network (WiFi or Ethernet).

## Author
Developed as an academic project by [Your Name].
