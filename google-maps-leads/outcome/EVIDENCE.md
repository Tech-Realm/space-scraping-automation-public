# Evidence: google-maps-leads

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check google-maps-leads`.

## Checks

```yaml
checks:
  - name: "free-route-osm"
    description: "free route: a few bakeries from OpenStreetMap, normalized (no key)"
    run: "o=$(mktemp) && c=$(mktemp) && python3 code/osm_places.py --bbox 31.45,74.25,31.60,74.45 --tag shop=bakery --limit 10 --out $o && python3 code/normalize_places.py $o $c --country PK && rm -f $o $c"
    expect_regex: "ok \\d+ places\\nok \\d+ leads"
    expect_exit: 0
    timeout: 400
    network: true
  - name: "normalize-fixture"
    description: "dedupe + phone normalization on a fixture"
    run: "o=$(mktemp) && python3 code/normalize_places.py outcome/fixtures/places.json $o --country PK && grep -c '+924211110000' $o && rm -f $o"
    expect_regex: "ok 2 leads \\(2 duplicates dropped\\)\\n1"
    expect_exit: 0
    network: false
```

## Version 1.1.0: 3 of 5 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:09:27 | apify-places | default | darwin-a8f040c2 | FAIL | 28.89 |
| 2026-12-04T18:01:15 | osm-overpass | default | darwin-a8f040c2 | FAIL | 33.35 |
| 2026-12-04T18:17:58 | osm-overpass | default | darwin-a8f040c2 | PASS | 39.76 |
| 2026-12-04T18:18:08 | osm-overpass | default | darwin-a8f040c2 | PASS | 9.95 |
| 2026-12-04T18:18:41 | osm-overpass | default | darwin-a8f040c2 | PASS | 33.09 |

## Inputs (fixtures)

- `outcome/fixtures/places.json`

