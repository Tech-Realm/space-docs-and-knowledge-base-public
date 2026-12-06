# docs-link-check

## Goal

Catch broken links, missing anchors, untitled and orphan pages in a markdown docs folder.

## Steps

1. `python3 code/linkcheck.py <docs_dir> [--root index.md]`.
2. Fix every PROBLEM line; exit code 1 blocks the deploy in CI.
3. Run before Docusaurus/Outline imports.

## Edge cases

- External links are not fetched (use lychee for that).
- Anchors follow GitHub-style slugs.

## Don'ts

- Don't silence orphans; link them or delete them.

## Check

`lp pack check docs-and-knowledge-base/docs-link-check` runs outcome/checks.yaml.
