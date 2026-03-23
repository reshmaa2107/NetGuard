import subprocess
import re
import platform
try:
    from scapy.all import ARP, Ether, srp
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False

def scan_network_scapy(ip_range):
    """
    Scan the network using Scapy. Requires administrative privileges.
    """
    try:
        # Create ARP packet
        arp = ARP(pdst=ip_range)
        # Create Ethernet frame
        ether = Ether(dst="ff:ff:ff:ff:ff:ff")
        # Stack them
        packet = ether/arp
        
        # Send packets and receive answers
        result = srp(packet, timeout=2, verbose=0)[0]
        
        devices = []
        for sent, received in result:
            devices.append({'ip': received.psrc, 'mac': received.hwsrc.lower()})
        return devices
    except Exception as e:
        print(f"Scapy scan failed: {e}")
        return None

def scan_network_arp_fallback():
    """
    Fallback method using 'arp -a' command. Works on Windows without admin privileges.
    """
    devices = []
    try:
        if platform.system() == "Windows":
            # Run arp -a on windows
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
            # Regex to match IP and MAC from Windows arp output
            # Format usually: 192.168.1.1       00-11-22-33-44-55     dynamic
            regex = re.compile(r'(\d{1,3}(?:\.\d{1,3}){3})\s+([0-9A-Fa-f]{2}(?:-[0-9A-Fa-f]{2}){5})')
            for line in result.stdout.splitlines():
                match = regex.search(line)
                if match:
                    ip = match.group(1)
                    mac = match.group(2).replace('-', ':').lower()
                    # Exclude multicast/broadcast addresses
                    if not ip.startswith('224.') and not ip.startswith('239.') and ip != '255.255.255.255':
                        if mac != 'ff:ff:ff:ff:ff:ff':
                            devices.append({'ip': ip, 'mac': mac})
        else:
            # Basic fallback for Linux/Mac
            result = subprocess.run(['arp', '-a'], capture_output=True, text=True)
            regex = re.compile(r'\((.*?)\) at (.*?)\s')
            for line in result.stdout.splitlines():
                match = regex.search(line)
                if match:
                    ip = match.group(1)
                    mac = match.group(2).lower()
                    devices.append({'ip': ip, 'mac': mac})
    except Exception as e:
        print(f"ARP fallback failed: {e}")
        
    # Deduplicate devices by MAC
    unique_devices = []
    seen_macs = set()
    for dev in devices:
        if dev['mac'] not in seen_macs:
            seen_macs.add(dev['mac'])
            unique_devices.append(dev)
            
    return unique_devices

def scan_network(ip_range="192.168.1.0/24"):
    """
    Main scanning function. Tries Scapy first, uses Windows `arp -a` fallback if it fails.
    """
    devices = None
    if SCAPY_AVAILABLE:
        devices = scan_network_scapy(ip_range)
    
    # If scapy isn't available or failed (e.g., due to no Npcap/admin), use fallback
    if not devices:
        print("Falling back to standard ARP table scan...")
        devices = scan_network_arp_fallback()
        
    return devices or []
