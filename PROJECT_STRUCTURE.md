# Project Structure Explained

## 📁 Root Directory
### `README.md`
- **Purpose**: Main project documentation and landing page
- **Contains**: Overview, setup instructions, detection queries, project structure
- **For**: New users to understand and use the project

### `PROJECT_STRUCTURE.md` (this file)
- **Purpose**: Detailed explanation of each file and directory
- **Contains**: What each file does and how they work together
- **For**: Developers understanding the codebase

### `LICENSE`
- **Purpose**: Legal terms for using this project
- **Contains**: MIT License permissions
- **For**: Anyone using or modifying the code

## 📁 scripts/ - Automation Scripts
### `wineventlog_simulator.py`
- **Purpose**: Generates realistic Windows security event logs
- **What it does**: 
  - Creates fake Event ID 4625 (failed logins), 4624 (successful logins)
  - Simulates brute-force attacks and normal user activity
  - Writes events to a log file that Splunk monitors
- **Usage**: `sudo ./scripts/wineventlog_simulator.py`

### `setup_splunk_configs.sh`
- **Purpose**: Automates Splunk configuration setup
- **What it does**:
  - Copies configuration files to Splunk
  - Creates the 'wineventlog' index
  - Restarts Splunk to apply changes
- **Usage**: `sudo ./scripts/setup_splunk_configs.sh`

## 📁 configs/ - Splunk Configuration Files
### `inputs.conf`
- **Purpose**: Tells Splunk what log files to monitor
- **What it configures**:
  - Monitors the simulated Windows event log file
  - Sets up the wineventlog index
  - Also monitors Linux auth logs as bonus

### `props.conf`
- **Purpose**: Tells Splunk how to parse and extract fields from logs
- **What it configures**:
  - Extracts EventCode, Account_Name, Workstation_Name fields
  - Makes log data searchable and filterable in Splunk

## 📁 docs/ - Documentation
### `lab_guide.md`
- **Purpose**: Step-by-step instructions for running the lab
- **Contains**: Detailed walkthrough from setup to detection
- **For**: Users following the hands-on lab

### `images/` (directory)
- **Purpose**: Store screenshots and diagrams
- **For**: Documentation visuals and examples

## 📁 splunk_apps/ - Splunk Applications (Future Use)
### `siem_lab/` (directory)
- **Purpose**: For packaging as a Splunk app
- **Future**: Could contain custom dashboards and saved searches

## 🔄 How Files Work Together

1. **User runs** `setup_splunk_configs.sh` → Configures Splunk
2. **User runs** `wineventlog_simulator.py` → Generates fake security events
3. **Splunk reads** `inputs.conf` → Knows what log file to monitor
4. **Splunk uses** `props.conf` → Knows how to parse the log data
5. **User follows** `lab_guide.md` → Learns how to detect attacks
6. **User refers to** `README.md` → Gets overview and quick start

## 🎯 File Dependencies
- `wineventlog_simulator.py` depends on Splunk being configured
- `setup_splunk_configs.sh` depends on files in `configs/` directory
- All scripts depend on Splunk Enterprise being installed
