#!/bin/bash
# Show connected Wi-Fi SSID, IP and gateway (macOS / Linux)
echo "Connected SSID:"
networksetup -getairportnetwork en0 2>/dev/null || nmcli -t -f active,ssid dev wifi | grep '^yes' | cut -d':' -f2

echo ""
echo "Local IP address:"
ipconfig getifaddr en0 2>/dev/null || hostname -I | awk '{print $1}'

echo ""
echo "Default gateway:"
netstat -nr | grep default | awk '{print $2}'
