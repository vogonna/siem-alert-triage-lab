#!/usr/bin/env python3
"""
Windows Event Log Simulator for SIEM Lab
Generates realistic Windows Security Event logs for Splunk analysis
"""

import time
import random
import logging
from datetime import datetime

# Windows Event Codes
EVENT_CODES = {
    'failed_login': 4625,
    'successful_login': 4624,
    'account_locked': 4740,
    'special_privilege': 4672
}

# Sample data
USERS = ['Administrator', 'Guest', 'SQLService', 'BackupUser', 'TestUser', 'svc_webapp']
WORKSTATIONS = ['WIN10-DESKTOP', 'WIN-SERVER01', 'LAPTOP-123', 'WORKSTATION-A', 'DC-01']
IP_ADDRESSES = ['192.168.1.100', '10.0.0.15', '172.16.1.200', '203.0.113.45']

def generate_winevent():
    """Generate a simulated Windows Event Log entry"""
    event_type = random.choices(
        ['failed_login', 'successful_login', 'account_locked', 'special_privilege'],
        weights=[60, 30, 5, 5]
    )[0]
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    user = random.choice(USERS)
    workstation = random.choice(WORKSTATIONS)
    ip = random.choice(IP_ADDRESSES)
    
    if event_type == 'failed_login':
        return f"{timestamp} EventCode=4625 Account_Name={user} Workstation_Name={workstation} Source_Network_Address={ip} Logon_Type=3 Status=0xC000006D"
    elif event_type == 'successful_login':
        return f"{timestamp} EventCode=4624 Account_Name={user} Workstation_Name={workstation} Source_Network_Address={ip} Logon_Type=2"
    elif event_type == 'account_locked':
        return f"{timestamp} EventCode=4740 Account_Name={user} Workstation_Name={workstation} Caller_Computer=DC-01"
    else:
        return f"{timestamp} EventCode=4672 Account_Name={user} Workstation_Name={workstation} Privileges=SeDebugPrivilege"

def main():
    """Main function to generate continuous event stream"""
    print("Starting Windows Event Log Simulator...")
    print("Events will be written to /opt/splunk/var/log/splunk/wineventlog_simulation.log")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            event = generate_winevent()
            print(event)
            
            # Write to Splunk monitor location
            with open('/opt/splunk/var/log/splunk/wineventlog_simulation.log', 'a') as f:
                f.write(event + '\n')
            
            # Random delay between events (2-30 seconds)
            time.sleep(random.uniform(2, 30))
            
    except KeyboardInterrupt:
        print("\nSimulation stopped.")

if __name__ == "__main__":
    main()
