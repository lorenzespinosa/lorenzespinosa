"""Write the latest posts from the site's RSS feed into README.md between the POSTS markers."""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://lorenzespinosa.com/blog/feed.xml"
LIMIT = 3
START, END = "<!-- POSTS:START -->", "<!-- POSTS:END -->"

req = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme-updater"})
with urllib.request.urlopen(req, timeout=30) as resp:
    root = ET.fromstring(resp.read())

lines = []
for item in root.iter("item"):
    title = item.findtext("title", "").strip()
    link = item.findtext("link", "").strip()
    date = parsedate_to_datetime(item.findtext("pubDate", "")).strftime("%b %d, %Y")
    lines.append(f"- [{title}]({link}) · {date}")
    if len(lines) == LIMIT:
        break

if not lines:
    sys.exit("feed has no items; README left unchanged")

with open("README.md", encoding="utf-8") as f:
    readme = f.read()

block = f"{START}\n" + "\n".join(lines) + f"\n{END}"
new, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
if n != 1:
    sys.exit("POSTS markers not found exactly once")

with open("README.md", "w", encoding="utf-8") as f:
    f.write(new)
