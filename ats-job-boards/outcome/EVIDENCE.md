# Evidence: ats-job-boards

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check ats-job-boards`.

## Checks

```yaml
checks:
  - name: "next-data-fixture"
    run: "python3 code/ats_extract.py outcome/fixtures/next.html 2>&1 >/dev/null"
    expect_stdout: "ok 2 jobs"
    expect_exit: 0
    network: false
  - name: "paylocity-fixture"
    run: "python3 code/ats_extract.py outcome/fixtures/paylocity.html --kind paylocity 2>&1 >/dev/null"
    expect_stdout: "ok 1 jobs"
    expect_exit: 0
    network: false
```

## Version 1.1.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T18:00:41 | local | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:00:41 | local | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T18:00:42 | local | default | darwin-a8f040c2 | PASS | 0.91 |
| 2026-12-04T18:13:45 | local | default | darwin-a8f040c2 | PASS | 0.4 |
| 2026-12-04T18:17:18 | local | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:17:18 | local | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:17:18 | local | default | darwin-a8f040c2 | PASS | 0.19 |

## Inputs (fixtures)

- `outcome/fixtures/next.html`
- `outcome/fixtures/paylocity.html`

