# Evidence: docusaurus-docs-site

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check docusaurus-docs-site`.

## Checks

```yaml
checks:
  - {"name": "config-loads", "run": "node -e \"const c=require('./code/site/docusaurus.config.js'); if(!c.title||!c.presets) process.exit(1); console.log('CONFIG OK', c.title)\"", "expect_stdout": "CONFIG OK"}
  - {"name": "links", "run": "python3 code/linkcheck.py code/site/docs --root intro.md", "expect_stdout": "LINKS OK"}
  - {"name": "build", "run": "rm -rf out/site && mkdir -p out && cp -R code/site out/site && cd out/site && npm install --no-audit --no-fund --loglevel=error >/dev/null && npx docusaurus build >/dev/null && test -f build/index.html && test -f build/docs/intro/index.html && echo BUILD OK", "expect_stdout": "BUILD OK", "timeout": 900, "network": true}
rubric:
  - "The outcome works for a real user: Build a Docusaurus docs site from markdown (static output we can host on Cloudflare Pages)"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:32:53 | node-local | default | darwin-a8f040c2 | PASS | 133.58 |
| 2026-12-04T10:14:02 | node-local | default | darwin-a8f040c2 | PASS | 173.97 |
| 2026-12-04T18:00:12 | node-local | default | darwin-a8f040c2 | PASS | 230.41 |
| 2026-12-04T18:01:42 | node-local | default | darwin-a8f040c2 | PASS | 89.94 |
| 2026-12-04T18:11:59 | node-local | default | darwin-a8f040c2 | PASS | 233.98 |
| 2026-12-04T18:19:59 | node-local | default | darwin-a8f040c2 | PASS | 163.26 |
| 2026-12-04T18:20:30 | node-local | default | darwin-a8f040c2 | PASS | 31.17 |
| 2026-12-04T18:20:58 | node-local | default | darwin-a8f040c2 | PASS | 27.96 |

