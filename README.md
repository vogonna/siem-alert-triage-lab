# siem-alert-triage-lab
Windows Event Log analysis and brute-force detection using Splunk


A hands-on lab demonstrating SIEM alert triage and log analysis using Splunk to detect Windows brute-force attacks.

## 🎯 Lab Objectives
- Ingest and analyze Windows Event Logs (Event ID 4625)
- Detect brute-force login attempts
- Create alerts for suspicious activity
- Build security dashboards


## 🛠️ Lab Setup

### Prerequisites
- Splunk Enterprise 9.3.0+
- Ubuntu/Linux environment
- (Optional) Windows 10 VM for real event logs

### Quick Start - Simulation Method

```bash
# Clone this repository
git clone https://github.com/YOUR_USERNAME/siem-alert-triage-lab.git
cd siem-alert-triage-lab

# Run the Windows event simulation
chmod +x scripts/wineventlog_simulator.py
sudo ./scripts/wineventlog_simulator.py


## 📊 Detection Queries

### Basic Brute Force Detection

```splunk
index=wineventlog EventCode=4625 earliest=-10m
| stats count by Account_Name, Workstation_Name
| where count > 5
| sort - count


### Advanced Detection with Time Analysis

```splunk
index=wineventlog EventCode=4625
| bin _time span=5m
| stats count by Account_Name, Workstation_Name, _time
| where count > 3
| timechart sum(count) by Account_Name


## 🚨 Alert Configuration

### Failed Login Alert
- **Condition:** More than 5 failed logins in 10 minutes
- **Search:** `index=wineventlog EventCode=4625 earliest=-10m | stats count | where count > 5`
- **Action:** Trigger security investigation workflow

## 📁 Project Structure
siem-alert-triage-lab/
├── README.md
├── scripts/
│ ├── wineventlog_simulator.py
│ └── setup_splunk_configs.sh
├── configs/
│ ├── inputs.conf
│ └── props.conf
├── splunk_apps/
│ └── siem_lab/
├── docs/
│ ├── lab_guide.md
│ └── images/
└── LICENSE


## 🔧 Technologies Used
- Splunk Enterprise
- Windows Event Logs (simulated)
- SIEM alerting
- Log analysis


## 📚 Additional Documentation
- [Project Structure Explained](PROJECT_STRUCTURE.md) - Detailed explanation of each file and directory
