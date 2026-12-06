# Evidence: docs-link-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check docs-link-check`.

## Checks

```yaml
checks:
  - {"name": "good-docs-pass", "run": "python3 code/linkcheck.py outcome/fixtures/good", "expect_stdout": "LINKS OK"}
  - {"name": "bad-docs-fail", "run": "python3 code/linkcheck.py outcome/fixtures/bad", "expect_exit": 1, "expect_regex": "broken link .*missing\\.md"}
rubric:
  - "The outcome works for a real user: Catch broken links, missing anchors, untitled and orphan pages in a markdown docs folder"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T10:11:08 | stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:56:21 | stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:56:21 | stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:56:21 | stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:08:04 | stdlib | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:08:05 | stdlib | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:08:05 | stdlib | default | darwin-a8f040c2 | PASS | 0.17 |

## Inputs (fixtures)

- `outcome/fixtures/bad`
- `outcome/fixtures/good`

