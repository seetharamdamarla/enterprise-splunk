# Enterprise SOC Deception Dashboard Queries

Use these updated queries to build a highly visual and comprehensive dashboard. 

## 1. Total Attack Volume (Single Value)
index=cowrie eventid="cowrie.login.*" 
| stats count

## 2. Honeypot Traps vs Blocked (Pie Chart)
index=cowrie eventid="cowrie.login.*" 
| eval Status=if(eventid=="cowrie.login.success", "Trapped (Allowed In)", "Blocked (Failed)") 
| stats count by Status

## 3. Top Brute-Forced Passwords (Bar Chart)
index=cowrie eventid="cowrie.login.*" 
| stats count by password 
| sort -count 
| head 10

## 4. Attacker Activity Timeline (Line Chart)
index=cowrie eventid="cowrie.login.*" 
| timechart count by src_ip

## 5. Attacker Keystrokes (Table)
index=cowrie eventid="cowrie.command.input" 
| table _time, src_ip, input
| rename input as "Command Executed", src_ip as "Attacker IP"

## 6. Malware Drops (Table)
index=cowrie eventid="cowrie.session.file_download" 
| table _time, src_ip, url, shasum
| rename shasum as "SHA-256 Hash", url as "Malware URL"
