#!/usr/bin/env python3
"""Le um feed RSS/Atom:  rss.py <url_do_feed> [quantidade]"""
import re, sys
import requests

url, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10
x = requests.get(url, timeout=25, headers={'User-Agent': 'bella-tools'}).text
itens = re.findall(r'<(?:item|entry)\b.*?</(?:item|entry)>', x, re.S)[:n]
for it in itens:
    t = re.search(r'<title[^>]*>(.*?)</title>', it, re.S)
    l = re.search(r'<link[^>]*href="([^"]+)"', it) or re.search(r'<link[^>]*>(.*?)</link>', it, re.S)
    clean = lambda s: re.sub(r'<!\[CDATA\[|\]\]>|<[^>]+>', '', s or '').strip()
    print(f"- {clean(t.group(1)) if t else '?'}\n  {clean(l.group(1)) if l else ''}")
