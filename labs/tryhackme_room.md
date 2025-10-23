# TryHackMe — Room: Basic Pentesting

## Goal
Practice initial enumeration and basic exploitation on a vulnerable machine.

## Steps (summary)
1. Performed network and service discovery: `nmap -sV -O <IP>`
2. Found open services: HTTP (80) and SSH (22).
3. Used directory discovery with `gobuster dir -u http://<IP> -w /usr/share/wordlists/dirb/common.txt`
4. Identified admin panel and tested authentication (only in lab environment).
5. Gained initial access via SSH and collected user-level evidence.

## Tools used
- nmap, gobuster, curl, hydra, ssh

## Learnings
- Importance of thorough enumeration
- Differences between automated and manual discovery
- Suggested mitigations: strong passwords, account lockout, input validation
