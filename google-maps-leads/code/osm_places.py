#!/usr/bin/env python3
"""Free route for leads: businesses from OpenStreetMap via the Overpass API (no key).

usage: python3 code/osm_places.py --bbox 31.45,74.25,31.60,74.45 --tag shop=bakery [--limit 200] --out places.json
Output items use the same field names as the Apify places actor, so normalize_places.py works on both.
Public Overpass servers are shared and rate limited: small boxes, one query at a time, cache the result.
For volume, run your own Overpass instance and set OVERPASS_URL.
"""
import argparse
import json
import os
import urllib.parse
import urllib.request

SERVERS = [os.environ.get("OVERPASS_URL")] if os.environ.get("OVERPASS_URL") else [
    "https://overpass-api.de/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
]


def query(q):
    last = None
    for url in SERVERS:
        try:
            req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(),
                                         headers={"User-Agent": "lp-osm-places/1.0 (logicpacks)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except Exception as e:  # busy server -> try the next one
            last = e
    raise SystemExit("all Overpass servers failed: %s" % last)


def item(e):
    t = e.get("tags", {})
    addr = ", ".join(x for x in (" ".join(y for y in (t.get("addr:housenumber"), t.get("addr:street")) if y), t.get("addr:suburb"), t.get("addr:city")) if x)
    c = e.get("center") or {"lat": e.get("lat"), "lon": e.get("lon")}
    return {"title": t.get("name", ""), "categoryName": t.get("shop") or t.get("amenity") or t.get("craft") or "",
            "address": addr, "city": t.get("addr:city", ""), "phone": t.get("phone") or t.get("contact:phone") or "",
            "website": t.get("website") or t.get("contact:website") or "", "placeId": "osm:%s/%s" % (e["type"], e["id"]),
            "url": "https://www.openstreetmap.org/%s/%s" % (e["type"], e["id"]), "lat": c.get("lat"), "lng": c.get("lon")}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bbox", required=True, help="south,west,north,east")
    ap.add_argument("--tag", required=True, help="key=value, e.g. shop=bakery or amenity=pharmacy")
    ap.add_argument("--limit", type=int, default=200); ap.add_argument("--out")
    a = ap.parse_args()
    k, v = a.tag.split("=", 1)
    q = '[out:json][timeout:60];nwr["%s"="%s"](%s);out center tags %d;' % (k, v, a.bbox, a.limit)
    items = [item(e) for e in query(q).get("elements", []) if e.get("tags", {}).get("name")]
    if a.out:
        json.dump(items, open(a.out, "w"), ensure_ascii=False, indent=1)
    print("ok %d places" % len(items))
