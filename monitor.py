import argparse
import requests
from datetime import datetime
import json
import os
from thefuzz import fuzz

def load_suppliers(filepath):
    """Load supplier names from the given file."""
    if not os.path.exists(filepath):
        print(f"Error: Supplier file '{filepath}' not found.")
        return []
    
    with open(filepath, 'r', encoding='utf-8') as f:
        # Read lines, strip whitespace, and ignore empty lines or comments
        suppliers = [line.strip() for line in f if line.strip() and not line.strip().startswith('#')]
    return suppliers

def fetch_recent_ransomware_list():
    """Fetch the recent ransomware list from ransomlook API."""
    url = "https://www.ransomlook.io/api/recent"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return []

def print_api_results(ransom_data, limit=3):
    """Print the fetched API response results."""
    if not ransom_data:
        print("No data to print.")
        return
        
    print(f"\n--- Outputting the top {limit} API response results ---")
    # Pretty-print the JSON objects
    print(json.dumps(ransom_data[:limit], indent=4, ensure_ascii=False))
    print("-" * 50 + "\n")

def monitor_suppliers(suppliers, ransom_data):
    """Compare suppliers against the ransomware data and report matches."""
    alerts = []
    
    for entry in ransom_data:
        post_title = entry.get('post_title', '') or ''
        description = entry.get('description', '') or ''
        
        # Combine title and description for searching
        search_text = f"{post_title} {description}".lower()
        
        for supplier in suppliers:
            # Robust fuzzy matching using partial ratio
            # A score > 85 typically means the supplier name is a very close substring match
            score = fuzz.partial_ratio(supplier.lower(), search_text)
            
            if score >= 85:
                alerts.append({
                    'supplier': supplier,
                    'group': entry.get('group_name', 'Unknown'),
                    'title': post_title,
                    'discovered': entry.get('discovered', 'Unknown'),
                    'description': description
                })
    
    return alerts

def main():
    parser = argparse.ArgumentParser(description="Monitor recent ransomware incidents against a supplier list.")
    parser.add_argument("supplier_file", help="Path to the supplier list text file (e.g., supplier.txt)")
    args = parser.parse_args()
    
    supplier_file = args.supplier_file
    
    # If the file doesn't exist directly and has no directory specified, look in the supplier directory
    if not os.path.exists(supplier_file) and not os.path.dirname(supplier_file):
        supplier_file = os.path.join("supplier", supplier_file)
        
    print(f"Loading suppliers from '{supplier_file}'...")
    suppliers = load_suppliers(supplier_file)
    if not suppliers:
        print("No suppliers to monitor. Exiting.")
        return
    print(f"Monitoring {len(suppliers)} suppliers.")
    
    print("Fetching recent ransomware incidents...")
    ransom_data = fetch_recent_ransomware_list()
    if not ransom_data:
        print("No ransomware data retrieved. Exiting.")
        return
    print(f"Retrieved {len(ransom_data)} recent incidents.")
    
    # Call the new function to print the returned results
    # print_api_results(ransom_data, limit=3)
    
    print("Checking for compromised suppliers...\n")
    alerts = monitor_suppliers(suppliers, ransom_data)
    
    if alerts:
        output_lines = []
        output_lines.append("!!! ALERT: THE FOLLOWING SUPPLIERS HAVE BEEN COMPROMISED !!!")
        output_lines.append("=" * 60)
        for alert in alerts:
            output_lines.append(f"Supplier:   {alert['supplier']}")
            output_lines.append(f"Ransomware: {alert['group']}")
            output_lines.append(f"Discovered: {alert['discovered']}")
            output_lines.append(f"Post Title: {alert['title']}")
            output_lines.append(f"Details:    {alert['description']}")
            output_lines.append("-" * 60)
            
        output_text = "\n".join(output_lines)
        print(output_text)
        
        # Write to alert directory
        date_str = datetime.now().strftime("%Y-%m-%d")
        base_name = os.path.basename(supplier_file)
        name_no_ext = os.path.splitext(base_name)[0]
        
        os.makedirs("alert", exist_ok=True)
        alert_filename = f"alert/alert_{date_str}_{name_no_ext}.txt"
        
        try:
            with open(alert_filename, "w", encoding="utf-8") as f:
                f.write(output_text + "\n")
            print(f"\n[+] Alert log successfully saved to: {alert_filename}")
        except Exception as e:
            print(f"\n[-] Failed to write alert file: {e}")
    else:
        print("No monitored suppliers were found in the recent ransomware list.")

if __name__ == "__main__":
    main()
