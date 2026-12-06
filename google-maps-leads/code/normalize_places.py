#!/usr/bin/env python3
"""Normalize Google Maps place results (Apify google-places style items) into a deduped leads CSV.

usage: python3 code/normalize_places.py items.json leads.csv [--country PK]
Dedupe key: placeId, else normalized phone, else (name, address).
"""
import csv
import json
import re
import sys

FIELDS = ["name", "category", "address", "city", "phone", "website", "rating", "reviews", "placeId", "url"]


def norm_phone(p, country="PK"):
    if not p:
        return ""
    d = re.sub(r"\D", "", p)
    if country == "PK":
        if d.startswith("0092"):
            d = d[2:]
        if d.startswith("0") and len(d) in (10, 11):
            d = "92" + d[1:]
        return "+" + d if d.startswith("92") else "+" + d
    return ("+" + d) if p.strip().startswith("+") else d


def row(it, country):
    return {
        "name": (it.get("title") or it.get("name") or "").strip(),
        "category": it.get("categoryName") or ", ".join(it.get("categories") or []),
        "address": it.get("address") or it.get("street") or "",
        "city": it.get("city") or "",
        "phone": norm_phone(it.get("phoneUnformatted") or it.get("phone") or "", country),
        "website": (it.get("website") or "").rstrip("/"),
        "rating": it.get("totalScore") or it.get("rating") or "",
        "reviews": it.get("reviewsCount") or "",
        "placeId": it.get("placeId") or "",
        "url": it.get("url") or "",
    }


def main():
    src, dst = sys.argv[1], sys.argv[2]
    country = sys.argv[sys.argv.index("--country") + 1] if "--country" in sys.argv else "PK"
    seen, out = set(), []
    for it in json.load(open(src)):
        r = row(it, country)
        if not r["name"]:
            continue
        key = r["placeId"] or r["phone"] or (r["name"].lower(), r["address"].lower())
        if key in seen:
            continue
        seen.add(key)
        out.append(r)
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader(); w.writerows(out)
    print("ok %d leads (%d duplicates dropped)" % (len(out), sum(1 for _ in json.load(open(src))) - len(out)))


if __name__ == "__main__":
    main()
