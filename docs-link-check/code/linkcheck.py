#!/usr/bin/env python3
"""Docs link check for a markdown folder (Docusaurus/Outline/BookStack exports): broken relative links, missing
#anchors, missing images, pages without a title, orphan pages (nothing links to them). Exit 1 on any problem.
usage: linkcheck.py <docs_dir> [--root index.md]    (MIT)"""
import os
import re
import sys

LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def slug(h):
    s = re.sub(r"[^\w\- ]", "", h.strip().lower())
    return re.sub(r"\s+", "-", s)


def anchors(text):
    return {slug(m.group(2)) for m in re.finditer(r"^(#{1,6})\s+(.+?)\s*#*$", text, re.M)}


def title(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if m and re.search(r"^title:\s*\S", m.group(1), re.M):
        return True
    return bool(re.search(r"^#\s+\S", text, re.M))


def check(root, entry="index.md"):
    pages = {}
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith((".md", ".mdx")):
                p = os.path.relpath(os.path.join(d, f), root)
                pages[p] = open(os.path.join(d, f), encoding="utf-8").read()
    probs, linked = [], set()
    for p, t in sorted(pages.items()):
        if not title(t):
            probs.append("%s: no title" % p)
        body = re.sub(r"```.*?```", "", t, flags=re.S)
        for m in LINK.finditer(body):
            u = m.group(1)
            if re.match(r"^[a-z]+:", u) or u.startswith("//"):
                continue
            path, _, anc = u.partition("#")
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), path)) if path else p
            if path and not os.path.exists(os.path.join(root, tgt)):
                probs.append("%s: broken link %s" % (p, u))
                continue
            linked.add(tgt)
            if anc and tgt in pages and slug(anc) not in anchors(pages[tgt]):
                probs.append("%s: missing anchor %s" % (p, u))
    for p in pages:
        if p != entry and p not in linked:
            probs.append("%s: orphan (nothing links here)" % p)
    return len(pages), probs


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    n, probs = check(a[0], a[a.index("--root") + 1] if "--root" in a else "index.md")
    for x in probs:
        print("PROBLEM " + x)
    print("LINKS %s: %d pages, %d problem(s)" % ("OK" if not probs else "FAIL", n, len(probs)))
    sys.exit(1 if probs else 0)
