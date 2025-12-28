import requests
import re
import json

url = "https://codolio.com/prince.singh004"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    print(f"Fetching {url}...")
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Failed: {response.status_code}")
        exit()
        
    content = response.text
    print(f"Content length: {len(content)}")
    
    # Check for Next.js data
    match = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', content)
    if match:
        print("Found __NEXT_DATA__!")
        data = json.loads(match.group(1))
        # Save to file for inspection
        with open("profile_data.json", "w", encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        print("Saved data to profile_data.json")
    else:
        print("No __NEXT_DATA__ found.")
        # Save raw html to inspect
        with open("profile.html", "w", encoding='utf-8') as f:
            f.write(content)
            
except Exception as e:
    print(f"Error: {e}")
