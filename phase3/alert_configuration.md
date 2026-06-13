# Proactive Alerting Setup in Splunk

1. Splunk Search for Alert:
index=* src_ip!=10.0.0.0/8
| lookup threat_intel_feed ioc_value AS dest_ip OUTPUT threat_label
| where isnotnull(threat_label)
| stats count by src_ip, dest_ip, threat_label

2. Alert Settings:
- Trigger Condition: Number of Results > 0
- Trigger: Once per result
- Throttle: Suppress for 1 hour per dest_ip to avoid alert fatigue.
- Severity: High

3. Actions:
- Send email to SOC alias.
- Add to triggered alerts index (`threat_alerts`).
