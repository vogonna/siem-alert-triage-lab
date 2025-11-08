#!/bin/bash
# Splunk Configuration Setup for SIEM Lab

echo "Setting up Splunk configurations for SIEM Lab..."

# Copy configurations to Splunk
sudo cp configs/inputs.conf /opt/splunk/etc/apps/search/local/
sudo cp configs/props.conf /opt/splunk/etc/apps/search/local/

# Create wineventlog index
sudo /opt/splunk/bin/splunk add index wineventlog

# Restart Splunk to apply configurations
sudo /opt/splunk/bin/splunk restart

echo "Setup complete! Start the simulator with: ./scripts/wineventlog_simulator.py"
