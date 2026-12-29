#!/usr/bin/env python3
"""Check status of affiliate links listed in affiliate-links.md."""
import re
import sys
import urllib.request
import urllib.error
from pathlib import Path

MD = Path(__file__).with_name("affiliate-links.md")

def extract_urls(md_text):
    urls = []
    for line in md_text.splitlines():
        if line.startswith("|") and "http" in line:
            for m in re.findall(r"https?://[^\s|)]+", line):
                urls.append(m.rstrip(".,;)"))
    return urls

def check(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, "ok"
    except urllib.error.HTTPError as e:
        return e.code, "http_error"
    except urllib.error.URLError as e:
        return None, f"url_error: {e.reason}"
    except Exception as e:
        return None, f"error: {e}"

def main():
    if not MD.exists():
        print(f"Not found: {MD}")
        sys.exit(1)
    urls = extract_urls(MD.read_text())
    if not urls:
        print("No URLs found in affiliate-links.md (placeholders only — nothing to check yet).")
        sys.exit(0)
    for u in urls:
        status, note = check(u)
        mark = "✅" if status == 200 else ("⚠️" if status in (301,302,303,307,308) else "❌")
        print(f"{mark} [{status}] {note}  {u}")

if __name__ == "__main__":
    main()
