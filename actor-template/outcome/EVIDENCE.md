# Evidence: actor-template

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check actor-template`.

## Checks

```yaml
checks:
  - name: "actor-crawls-fixture"
    description: "crawl a 2-page local fixture site and validate the dataset"
    run: "sh code/check_actor.sh"
    expect_regex: "^ok dataset has 2 items"
    expect_exit: 0
    timeout: 60
    network: false
```

## Version 1.1.0: 6 of 6 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T18:00:41 | local | default | darwin-a8f040c2 | PASS | 0.82 |
| 2026-12-04T18:00:43 | local | default | darwin-a8f040c2 | PASS | 1.89 |
| 2026-12-04T18:00:44 | local | default | darwin-a8f040c2 | PASS | 1.34 |
| 2026-12-04T18:13:45 | local | default | darwin-a8f040c2 | PASS | 1.45 |
| 2026-12-04T18:13:46 | local | default | darwin-a8f040c2 | PASS | 0.95 |
| 2026-12-04T18:13:47 | local | default | darwin-a8f040c2 | PASS | 1.03 |

## Inputs (fixtures)

- `outcome/fixtures/site`

