import urllib.request
import json

BASE_URL = "https://catalog.data.gov/api/3/action/package_search"

def fetch_datasets(limit, offset):
    url = f"{BASE_URL}?rows={limit}&start={offset}"
    print("Fetching", url)
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    if not data["success"]:
        raise Exception(f"API request failed: {data.get('error')}")
    return data["result"]

def save_to_file(datasets, filename):
    with open(filename, "w") as f:
        json.dump(datasets, f, indent=2)

first_1000 = fetch_datasets(limit=1000, offset=0)
save_to_file(first_1000, "output/datasets_1_to_1000.json")

second_1000 = fetch_datasets(limit=1000, offset=1000)
save_to_file(second_1000, "output/datasets_1001_to_2000.json")

print("Done!")
