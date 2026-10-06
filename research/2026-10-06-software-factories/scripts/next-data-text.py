"""Dump string fields of a Next.js page's __NEXT_DATA__ postData (blog body is there as markdown/html).
Usage: python3 -I next-data-text.py PAGE.html > PAGE.body.txt"""
import json, re, sys, html
src = open(sys.argv[1], encoding="utf-8").read()
m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', src, re.S)
d = json.loads(m.group(1))["props"]["pageProps"]
def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items(): walk(v, f"{path}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x): walk(v, f"{path}[{i}]")
    elif isinstance(x, str) and len(x) > 200:
        t = re.sub(r"<[^>]+>", " ", html.unescape(x))
        print(f"## {path}\n{t}\n")
walk(d)
