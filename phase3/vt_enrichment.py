#!/usr/bin/env python3
import csv
import json
import os
import time
import requests

# Set your API key in the environment: export VT_API_KEY="your_api_key_here"
VT_API_KEY = os.environ.get("VT_API_KEY")
if not VT_API_KEY:
    print("Error: VT_API_KEY environment variable not set. Please run:")
    print("export VT_API_KEY=\"your_key_here\"")
    exit(1)

HEADERS = {
    "accept": "application/json",
    "x-apikey": VT_API_KEY
}

# Input and Output Files
INPUT_CSV = "splunk_export.csv" # The file exported by Splunk
OUTPUT_CSV = "threat_intel_feed.csv"

def get_ip_report(ip):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.json()
    return None

def get_hash_report(file_hash):
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.json()
    return None

def process_ioc(ioc_value, ioc_type):
    print(f"Processing {ioc_type}: {ioc_value}")
    if ioc_type == "ip":
        report = get_ip_report(ioc_value)
    elif ioc_type == "hash":
        report = get_hash_report(ioc_value)
    else:
        return None
        
    if report and 'data' in report and 'attributes' in report['data']:
        attrs = report['data']['attributes']
        stats = attrs.get('last_analysis_stats', {})
        malicious = stats.get('malicious', 0)
        total = sum(stats.values())
        
        # Determine threat label based on malicious count
        if malicious >= 5:
            threat_label = "Critical"
        elif malicious >= 1:
            threat_label = "Suspicious"
        else:
            threat_label = "Clean"
            
        return {
            "ioc_value": ioc_value,
            "ioc_type": ioc_type,
            "malicious_count": malicious,
            "total_engines": total,
            "threat_label": threat_label,
            "last_seen": int(time.time())
        }
    return None

def main():
    if not os.path.exists(INPUT_CSV):
        print(f"Input file {INPUT_CSV} not found. Please export from Splunk first.")
        # Create a dummy file for demonstration purposes if it doesn't exist
        with open(INPUT_CSV, "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["ioc_value", "ioc_type"])
            writer.writerow(["8.8.8.8", "ip"])
            writer.writerow(["275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f", "hash"]) # EICAR
        print(f"Created a sample {INPUT_CSV} for testing.")

    results = []
    with open(INPUT_CSV, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ioc_value = row.get("ioc_value")
            ioc_type = row.get("ioc_type", "ip")
            
            if ioc_value:
                enriched_data = process_ioc(ioc_value, ioc_type)
                if enriched_data:
                    results.append(enriched_data)
                # Respect free tier rate limit (4 req/min = 15 sec delay)
                time.sleep(15) 

    if results:
        with open(OUTPUT_CSV, "w", newline='') as f:
            fieldnames = ["ioc_value", "ioc_type", "malicious_count", "total_engines", "threat_label", "last_seen"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for r in results:
                writer.writerow(r)
        print(f"Successfully wrote {len(results)} enriched IOCs to {OUTPUT_CSV}")
    else:
        print("No results processed.")

if __name__ == "__main__":
    main()
