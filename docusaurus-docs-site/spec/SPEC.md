# docusaurus-docs-site

## Goal

Build a Docusaurus docs site from markdown (static output we can host on Cloudflare Pages).

## Steps

1. Write docs as markdown in `code/site/docs/` (front matter `title`, `sidebar_position`).
2. `npm install && npx docusaurus build` -> static site in `build/`.
3. Check links first: `python3 code/linkcheck.py code/site/docs --root intro.md`.
4. Deploy `build/` to Cloudflare Pages.

## Edge cases

- Docusaurus fails the build on broken internal links (onBrokenLinks: 'throw'), which is what we want.
- Node 18+ required.

## Don'ts

- Don't commit node_modules or build/.

## Check

`lp pack check docs-and-knowledge-base/docusaurus-docs-site` runs outcome/checks.yaml.
