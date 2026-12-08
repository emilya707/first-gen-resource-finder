import pandas as pd
import requests
import time
from pathlib import Path

# Load the resource dataset
data = pd.read_csv(Path(__file__).parent / "resources.csv")

working = 0
blocked = 0
broken = 0
unverified = 0

# Reuse connections and identify requests
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

# Check each resource URL
for _, resource in data.iterrows():
    title = resource["title"]
    url = resource["url"]

    response = None
    error = None

    # Retry temporary failures up to three times
    for attempt in range(3):
        try:
            response = session.get(
                url,
                timeout=20,
                allow_redirects=True
            )

            if response.status_code not in [429, 500, 502, 503, 504]:
                break

        except requests.RequestException as e:
            response = None
            error = str(e)

        if attempt < 2:
            time.sleep(2 ** attempt)

    # Report the result
    if response is None:
        print(f"UNVERIFIED: {title}")
        print(f"URL: {url}")
        print(f"Error: {error}")
        unverified += 1

    elif 200 <= response.status_code < 300:
        print(f"WORKING: {title}")
        working += 1

    elif response.status_code in [401, 403, 429]:
        print(f"BLOCKED: {title} ({response.status_code})")
        print(url)
        blocked += 1

    elif response.status_code in [404, 410]:
        print(f"BROKEN: {title} ({response.status_code})")
        print(url)
        broken += 1

    else:
        print(f"UNVERIFIED: {title} ({response.status_code})")
        print(url)
        unverified += 1

    # Avoid sending requests too quickly
    time.sleep(0.3)

session.close()

# Display summary
print("\nLink Check Summary")
print(f"Total resources: {len(data)}")
print(f"Working links: {working}")
print(f"Blocked requests: {blocked}")
print(f"Broken links: {broken}")
print(f"Unverified links: {unverified}")
print(f"Links needing review: {blocked + broken + unverified}")
print(f"Success rate: {working / len(data) * 100:.1f}%")