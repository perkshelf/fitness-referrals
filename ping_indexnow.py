#!/usr/bin/env python3
"""Tell Bing/Yandex/etc. (via IndexNow) that the site's pages changed. Google doesn't use IndexNow; it reads sitemap.xml."""
import json
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

data = json.loads((Path(__file__).parent / "codes.json").read_text())
site = data["site"]
base = site["url"].rstrip("/")
urls = [base + "/"] + [f"{base}/{p['slug']}/" for p in data["programs"]]
body = json.dumps({
    "host": urlparse(base).netloc,
    "key": site["indexnow_key"],
    "keyLocation": f"{base}/{site['indexnow_key']}.txt",
    "urlList": urls,
}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow:", r.status, "for", len(urls), "URLs")
