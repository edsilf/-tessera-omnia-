# Sources

One external source per file. This is the receipt layer: what the page said, who wrote it, when it was published, and when it was checked. Notes should point here instead of burying raw URLs only in running prose.

## Format

- Filename: descriptive kebab-case that matches the source, ending in `.md`
- Copy `_template.md` when ingesting a new source
- Required fields: URL, author (if known), publication or upload date (if known), checked date, short summary
- `Checked` is the date someone in this workspace actually opened or scraped the live page, not the date the page was written
- Status should be `checked against the linked page`, `unchecked`, or `stale`
- Never invent a citation, URL, quote, or check date
- Create source files only for real pages that have been ingested (see `skills-drafts/ingest-source.md`)

Templates are the only placeholder files in this folder.
