import sys
from bs4 import BeautifulSoup
import httpx
import json

url = sys.argv[1]

page = httpx.get(url)
soup = BeautifulSoup(page.text, "html.parser")

anchor = soup.select_one("div.remove_sub_text > a")
jam_id = anchor["href"].split("/")[2]

entries = httpx.get(f"https://itch.io/jam{jam_id}/entries.json").json()

print(json.dumps(entries, ensure_ascii=False, ident=4))