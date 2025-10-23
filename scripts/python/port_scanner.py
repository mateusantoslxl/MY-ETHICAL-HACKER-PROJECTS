#!/usr/bin/env python3
"""
Basic TCP port scanner (educational).
Usage: run in a lab or authorized network only.
"""
import socket

target = input("Enter IP or domain to scan: ")
ports = [21,22,23,25,53,80,110,143,443,3306]

print(f"\n[+] Scanning {target}...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is OPEN")
    s.close()

print("\n[✓] Scan completed!")
