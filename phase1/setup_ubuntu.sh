#!/bin/bash
# Run this on the Ubuntu VM as root or with sudo

echo "[*] Reconfiguring real OpenSSH daemon to listen on port 65222..."
sed -i 's/^#Port 22/Port 65222/' /etc/ssh/sshd_config
sed -i 's/^Port 22/Port 65222/' /etc/ssh/sshd_config
# Add Port 65222 if it wasn't there
grep -q "^Port 65222" /etc/ssh/sshd_config || echo "Port 65222" >> /etc/ssh/sshd_config

systemctl restart sshd

echo "[*] Verifying port 22 is free..."
ss -tlnp | grep :22

echo "[*] Installing Cowrie dependencies..."
apt-get update
apt-get install -y git python3 python3-venv python3-dev libssl-dev libffi-dev build-essential authbind

echo "[*] Creating non-root cowrie user..."
useradd -m -s /bin/bash cowrie

echo "[*] Setup Complete."
echo "[*] Next Step: Switch to the cowrie user ('su - cowrie'), clone Cowrie, and set up the virtual environment."
