import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

print("=== STARTING LIVE WEB SCRAPER & BIG DATA MINER ===")
start = time.time()

# Target a massive, text-heavy page
url = "https://wikipedia.org"
response = requests.get(url)

print(f"[DOWNLOAD COMPLETE] Downloaded {len(response.text)} bytes of HTML.")
print("Parsing HTML DOM tree and extracting tokens... (CPU Bottleneck active)")

soup = BeautifulSoup(response.text, 'html.parser')

# Heavy text loop: Find every single link text and hyperlink on the page
links_data = []
for link in soup.find_all('a'):
    text = link.text.strip()
    href = link.get('href')
    if text and href:
        links_data.append({"Text": text, "URL": href})

# Convert to Data Frame
df = pd.DataFrame(links_data)
print(f"\nSuccessfully extracted {len(df)} data links!")
print(f"Total processing time on 2015 hardware: {time.time() - start:.2f} seconds.")
print(df.head(15)) # Shows the data matrix
