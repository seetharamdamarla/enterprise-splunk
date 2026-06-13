#!/bin/bash
# Attack simulation commands to run from Kali Linux

echo "Provide the target Ubuntu IP:"
read -r UBUNTU_IP

echo ""
echo "[*] 1. Reconnaissance"
echo "Command: nmap -sV -p 22 $UBUNTU_IP"
echo "-> Run this to identify the SSH service banner (Cowrie mimics OpenSSH)."
echo ""

echo "[*] 2. Brute Force (Generates cowrie.login.failed logs)"
echo "Command: hydra -l root -P /usr/share/wordlists/rockyou.txt ssh://$UBUNTU_IP -t 4"
echo "-> Run this to generate failed login attempts."
echo ""

echo "[*] 3. Exploitation (Generates cowrie.login.success & cowrie.session.connect)"
echo "Command: ssh root@$UBUNTU_IP"
echo "-> Log in (any password works by default) to establish an interactive session."
echo ""

echo "[*] 4. Post-Exploitation (Run these inside the SSH session)"
echo "whoami"
echo "id"
echo "cat /etc/passwd"
echo "uname -a"
echo "-> These commands will be logged as cowrie.command.input."
echo ""

echo "[*] 5. Simulated Malware Drop (Run inside the SSH session)"
echo "wget http://secure.eicar.org/eicar.com"
echo "-> This generates a cowrie.session.file_download event with a SHA-256 hash."
echo ""
