import sys
from bs4 import BeautifulSoup
import httpx
import json

url = sys.argv[1]

page = httpx.get(url)
soup = BeautifulSoup(page.text, "html.parser")

btn = soup.select_one("button.join_jam_btn")
jam_id = btn["data-href"].split("/")[2]

#entries = httpx.get(f"https://itch.io/jam{jam_id}/entries.json").json()

print(jam_id)

#print(json.dumps(entries, ensure_ascii=False, indent=4))

#print(page.text)