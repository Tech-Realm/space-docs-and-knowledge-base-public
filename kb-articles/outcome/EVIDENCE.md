# Evidence: kb-articles

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check kb-articles`.

## Checks

```yaml
checks:
  - {"name": "reference-flow", "run": "python3 code/refflow.py scenario code/schema.json outcome/fixtures/scenario.json --out outcome/out", "expect_stdout": "FLOW OK"}
  - {"name": "export-readable", "run": "python3 -c \"import glob,os;fs=glob.glob('outcome/out/*.csv')+glob.glob('outcome/out/*.json');assert fs and all(os.path.getsize(f)>20 for f in fs);print('EXPORTS',len(fs))\"", "expect_regex": "EXPORTS [1-9]"}
rubric:
  - "The outcome works for a real user: Publish help-centre articles through draft and review, search them and export"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:57 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T10:11:09 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T17:56:25 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:56:25 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:56:25 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:08:07 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:08:07 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:08:07 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.12 |

## Inputs (fixtures)

- `outcome/fixtures/scenario.json`

