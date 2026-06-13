#!/bin/bash
# Run this on the Ubuntu VM as root to forward Port 22 to Cowrie's 2222

echo "[*] Setting up iptables PREROUTING rule to forward port 22 -> 2222"
iptables -t nat -A PREROUTING -p tcp --dport 22 -j REDIRECT --to-port 2222

echo "[*] Installing iptables-persistent to save the rules across reboots..."
export DEBIAN_FRONTEND=noninteractive
apt-get install -y iptables-persistent netfilter-persistent

echo "[*] Saving iptables rules..."
netfilter-persistent save
netfilter-persistent reload

echo "[*] Success. Traffic on port 22 is now redirected to Cowrie on port 2222."
