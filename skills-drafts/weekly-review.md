# Weekly review

Audit Tessera Omnia for stale sources, missing receipts, conflicting decisions, and unfinished inbox items. This is a review procedure, not a scheduler. Run it when the user asks, or as part of a later weekly routine.

## Steps

1. Read `HOME.md`, `inbox.md`, `decisions.md`, and `RULES.md`.
2. Inspect `notes/`, `traditions/`, `thinkers/`, `texts/`, `media/`, `questions/`, and `sources/` for:
   - claims with no source URL or no local `sources/` file
   - source files missing a checked date
   - sources whose checked date is old relative to the "Recheck when" note, or older than about 90 days for living web pages
   - broken or obviously placeholder `[[wikilinks]]`
   - invented-looking citations or quotes (flag them; do not silently "fix" a quote)
3. Flag potentially outdated claims. Do not treat them as false; say they may be stale.
4. Identify conflicting *active* decisions, unanswered open questions, and unfinished inbox items.
5. Check `raw/chatgpt-export/` for a newly arrived export that has not been imported yet, and mention it if present.
6. Return a prioritized checklist with exact filenames and a suggested next action for each item.
7. Do not edit knowledge files, and do not claim to have rechecked a live URL, without the user's approval. If he approves a recheck, use Firecrawl and update the source's checked date.

## Output shape

- What looks healthy
- What is stale, unsourced, or in conflict (with paths)
- Inbox and import status
- Recommended next actions, in order
