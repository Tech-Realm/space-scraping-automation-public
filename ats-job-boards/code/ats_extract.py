#!/usr/bin/env python3
"""Extract job postings from public job-board pages that embed their data as JSON.

  python3 code/ats_extract.py <file-or-url> [--kind auto|next|paylocity]

Supports: Next.js pages (`<script id="__NEXT_DATA__">`, used by several boards and ATSs) and Paylocity
boards (`window.pageData = {...}`). Prints one JSON object per job: company, title, location, posted, id, url.
"""
import json
import re
import sys
import urllib.request


def load(src):
    if src.startswith(("http://", "https://")):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0 (lp ats_extract)"})
        return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    return open(src, encoding="utf-8").read()


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def from_next(html):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return []
    data = json.loads(m.group(1))
    out = []
    for d in walk(data):
        if "title" in d and ("company" in d or "companyName" in d) and ("location" in d or "jobKey" in d):
            loc = d.get("location")
            out.append({"company": d.get("company") or d.get("companyName"), "title": d.get("title"),
                        "location": loc if isinstance(loc, str) else json.dumps(loc), "posted": d.get("dateOnIndeed") or d.get("datePosted"),
                        "id": d.get("jobKey") or d.get("id"), "url": d.get("url")})
    return out


def from_paylocity(html):
    m = re.search(r"window\.pageData\s*=\s*(\{.*?\});\s*\n", html, re.S)
    if not m:
        return []
    data = json.loads(m.group(1))
    out = []
    for j in data.get("Jobs", []):
        addr = (j.get("JobLocation") or {}).get("Address") or {}
        out.append({"company": data.get("CompanyName"), "title": j.get("JobTitle"),
                    "location": ", ".join(x for x in (addr.get("City"), addr.get("State")) if x),
                    "posted": j.get("PublishedDate"), "id": j.get("JobId"),
                    "url": "https://recruiting.paylocity.com/Recruiting/Jobs/Details/%s" % j.get("JobId")})
    return out


if __name__ == "__main__":
    html = load(sys.argv[1])
    kind = sys.argv[sys.argv.index("--kind") + 1] if "--kind" in sys.argv else "auto"
    jobs = (from_next(html) if kind in ("auto", "next") else []) or (from_paylocity(html) if kind in ("auto", "paylocity") else [])
    for j in jobs:
        print(json.dumps(j))
    print("ok %d jobs" % len(jobs), file=sys.stderr)
