#!/bin/sh
# Run the actor against the local fixture site and count dataset items.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
st=$(mktemp -d); trap 'rm -rf "$st"' EXIT
sh "$here/code/with_local_site.sh" "$here/outcome/fixtures/site" \
  "python3 '$here/code/main.py' --storage '$st' --input '{\"startUrls\": [\"'\"\$URL\"'\"], \"maxPages\": 10, \"delaySeconds\": 0}'"
n=$(ls "$st/datasets/default" | wc -l | tr -d ' ')
python3 - "$st" <<'PY'
import json, os, sys
d = os.path.join(sys.argv[1], "datasets", "default")
items = [json.load(open(os.path.join(d, f))) for f in sorted(os.listdir(d))]
titles = sorted(i["title"] for i in items)
assert titles == ["About us", "Fixture home"], titles
assert all(i["status"] == 200 for i in items)
PY
echo "ok dataset has $n items with the expected titles"
