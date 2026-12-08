import pandas as pd
import requests
from pathlib import Path

# Load the resource dataset
data = pd.read_csv(Path(__file__).parent / "resources.csv")

working = 0
failed = 0

# Check each resource URL
for _, resource in data.iterrows():
    title = resource["title"]
    url = resource["url"]

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            print(f"WORKING: {title}")
            working += 1
        else:
            print(f"CHECK: {title} ({response.status_code})")
            print(url)
            failed += 1

    except requests.RequestException:
        print(f"CHECK: {title}")
        print(url)
        failed += 1

# Display summary
print("\nLink Check Summary")
print(f"Total resources: {len(data)}")
print(f"Working links: {working}")
print(f"Links needing review: {failed}")