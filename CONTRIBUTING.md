# Contributing

Thanks for helping keep this list useful. The bar is high on purpose — a list of 379 verified
repositories is more useful than a list of 2,000 links, half of them dead.

## What belongs here

Every entry must be **a code repository that a developer can clone and run** in a legal
AI workflow. That means one of:

- an MCP server exposing legal data or legal tools
- an agent skill / prompt pack (`SKILL.md`, playbooks) for legal work
- an open-weight legal or legal-adapted model
- code that builds a legal corpus (statute scrapers, court scrapers)
- citation parsing / verification / legal retrieval tooling
- document processing for legal files (OCR, redaction, redlining, diffing)
- a legal AI benchmark, eval suite, or rubric
- a self-hostable full-stack legal platform
- a general agent harness that legal projects are actually built on

## What does NOT belong

- **Data portals and API landing pages** (CourtListener REST, EUR-Lex, Westlaw, etc.).
  If it has no cloneable code, it is out of scope — even if it is legal and useful.
  Other lists cover those; this one covers software.
- **Closed-source SaaS products.**
- **Paper-only repositories with no runnable code.**
- **Abandoned repos** — unless you are *removing* them or marking them. We keep a few
  🟡/🔴 entries on purpose so readers know what to avoid; new additions should be 🟢.

## Entry format

Entries are one line:

```
- [owner/repo](https://github.com/owner/repo) — one-line description · `Lang` `License` 🟢 2026-11
```

The status mark and trailing date are generated from the GitHub API (`pushed_at`). Do not
hand-write them; if a status looks wrong, open an issue and we will re-sync.

## Submitting

1. Open a PR that edits `data/readme.json` (add one object to the array) — **or** just open
   an issue with the repo URL and we will fetch it.
2. Include: `full`, `url`, `desc`, `stars`, `lang`, `lic`, `pushed`, `cat`.
3. `cat` must be one of: `platform`, `harness`, `mcp`, `skills`, `model`, `data`,
   `retrieval`, `docproc`, `benchmark`, `awesome`, `general`.
4. One-line description: what it does and for whom, in under ~140 characters, no marketing.

## Regenerating the README

```bash
python3 scripts/build_readme.py
```

This rebuilds `README.md` and `README.zh.md` from `data/readme.json`. Both languages are
generated from the same data, so they never drift apart.

## Licensing

By contributing you agree your contributions are released under CC0 (list content). Linked
projects keep their own licenses.
