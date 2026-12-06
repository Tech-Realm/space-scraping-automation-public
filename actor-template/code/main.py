#!/usr/bin/env python3
"""Apify-style actor, stdlib only: INPUT -> crawl -> dataset items.

Local storage layout matches Apify's (so the same code runs on the platform or locally):
  storage/key_value_stores/default/INPUT.json   input (or env ACTOR_INPUT as JSON)
  storage/datasets/default/000000001.json ...   one JSON file per item
  storage/key_value_stores/default/OUTPUT.json  run summary

usage: python3 code/main.py [--storage DIR] [--input '{"startUrls": [...]}']
"""
import argparse
import html.parser
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

UA = "lp-actor-template/1.0 (+https://logicpacks.io)"


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""; self.h1 = ""; self.desc = ""; self.links = []
        self._in = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("title", "h1"):
            self._in = tag
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.desc = a.get("content") or ""
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])

    def handle_endtag(self, tag):
        if tag == self._in:
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "h1" and not self.h1:
            self.h1 += data


def canonical(url):
    """Drop fragments and a trailing index.html so one page is not crawled twice."""
    url = urllib.parse.urldefrag(url)[0]
    return re.sub(r"/index\.html?$", "/", url)


def load_input(storage, cli):
    if cli:
        return json.loads(cli)
    if os.environ.get("ACTOR_INPUT"):
        return json.loads(os.environ["ACTOR_INPUT"])
    p = os.path.join(storage, "key_value_stores", "default", "INPUT.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def fetch(url, timeout):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        ctype = r.headers.get("Content-Type", "")
        body = r.read(2_000_000).decode("utf-8", "replace")
        return r.status, ctype, body


def allowed(url, cache):
    p = urllib.parse.urlsplit(url)
    base = "%s://%s" % (p.scheme, p.netloc)
    if base not in cache:
        rp = urllib.robotparser.RobotFileParser(base + "/robots.txt")
        try:
            rp.read()
        except Exception:
            rp = None
        cache[base] = rp
    rp = cache[base]
    return True if rp is None else rp.can_fetch(UA, url)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--storage", default="storage")
    ap.add_argument("--input")
    a = ap.parse_args()
    inp = load_input(a.storage, a.input)
    starts = [s["url"] if isinstance(s, dict) else s for s in inp.get("startUrls", [])]
    if not starts:
        raise SystemExit("input.startUrls is required")
    max_pages = int(inp.get("maxPages", 20))
    same_host = bool(inp.get("sameHostOnly", True))
    delay = float(inp.get("delaySeconds", 0.5))
    pattern = re.compile(inp.get("urlPattern", ".*"))
    ds = os.path.join(a.storage, "datasets", "default")
    kv = os.path.join(a.storage, "key_value_stores", "default")
    os.makedirs(ds, exist_ok=True); os.makedirs(kv, exist_ok=True)
    hosts = {urllib.parse.urlsplit(u).netloc for u in starts}
    queue, seen, n, errors, robots = list(starts), set(), 0, 0, {}
    while queue and n < max_pages:
        url = canonical(queue.pop(0))
        if url in seen:
            continue
        seen.add(url)
        if not allowed(url, robots):
            continue
        try:
            status, ctype, body = fetch(url, 20)
        except Exception as e:
            errors += 1
            print("error", url, type(e).__name__, file=sys.stderr)
            continue
        if "html" not in ctype:
            continue
        pg = Page(); pg.feed(body)
        n += 1
        item = {"url": url, "status": status, "title": pg.title.strip(), "h1": pg.h1.strip(),
                "description": pg.desc.strip(), "links": len(pg.links), "scrapedAt": int(time.time())}
        with open(os.path.join(ds, "%09d.json" % n), "w") as f:
            json.dump(item, f)
        for href in pg.links:
            nxt = canonical(urllib.parse.urljoin(url, href))
            if not nxt.startswith(("http://", "https://")) or nxt in seen:
                continue
            if same_host and urllib.parse.urlsplit(nxt).netloc not in hosts:
                continue
            if pattern.search(nxt):
                queue.append(nxt)
        time.sleep(delay)
    out = {"items": n, "errors": errors, "visited": len(seen)}
    json.dump(out, open(os.path.join(kv, "OUTPUT.json"), "w"))
    print("ok actor finished: %d items, %d errors" % (n, errors))


if __name__ == "__main__":
    main()
