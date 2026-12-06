# kb-articles

## Goal

Publish help-centre articles through draft and review, search them and export. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

## Steps

1. draft -> review -> published (-> archived); no publishing without review.
2. Slugs are unique; search covers title and body.
3. Export JSON for the help widget or a static help page.

## Edge cases

- Renaming a slug breaks links; keep a redirect list.

## Don'ts

- Don't paste customer conversations into articles.

## Check

`lp pack check docs-and-knowledge-base/kb-articles` runs outcome/checks.yaml.
