import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.bbc.com/news"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response  = requests.get(url, headers = headers)

print(response.status_code)

#parse html

soup = BeautifulSoup(response.text, "html.parser")

# Find headlines using multiple selectors for better coverage
headlines = []
headlines.extend(soup.find_all("h3"))
headlines.extend(soup.find_all("h2"))

# Filter and collect headline data
data = []
seen_headlines = set()

for h in headlines:
    text = h.text.strip()
    if text and text not in seen_headlines and len(text) > 10:  # Filter out short/duplicate text
        data.append({"headline": text})
        seen_headlines.add(text)
        print(f"Found: {text}")

# Save to CSV
if data:
    df = pd.DataFrame(data)
    df.to_csv("bbc_headlines.csv", index=False)
    print(f"\nSaved {len(data)} headlines to bbc_headlines.csv")
    print(df.head())
else:
    print("No headlines found")