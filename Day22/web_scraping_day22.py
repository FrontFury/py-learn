# Python Web Scraping (requests & BeautifulSoup4) — Complete Examples (Day 22)
# Prepared for: Estiak Ahamed Tasin

import json
import requests
from bs4 import BeautifulSoup

# ==========================================
# 1. FETCHING WEBPAGE & PARSING WITH BEAUTIFULSOUP
# ==========================================
url = "https://archive.ics.uci.edu/ml/datasets.php"

try:
    response = requests.get(url, timeout=10)
    print("Status Code:", response.status_code)  # 200 means success

    content = response.content
    soup = BeautifulSoup(content, "html.parser")
    print("Title Tag :", soup.title)
    print("Title Text:", soup.title.get_text())

    tables = soup.find_all("table", {"cellpadding": "3"})
    if tables:
        table = tables[0]
        for td in table.find("tr").find_all("td"):
            print(td.text.strip())
except Exception as e:
    print("Network/Parsing note:", e)


# ==========================================
# 2. LOADING SCRAPPED DATA FROM scrapped_data.json
# ==========================================
print("\n--- Reading scrapped_data.json ---")
with open("scrapped_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Total categories: {len(data)}")
for entry in data:
    print(f"\n[{entry['category']}]")
    for k, v in entry.items():
        if k != "category":
            print(f"  {k}: {v}")
