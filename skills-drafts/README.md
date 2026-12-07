# Skill drafts

Draft procedures for Tessera Omnia. These are not installed bot skills yet. Follow the matching file when doing the job, and keep the procedure here in sync if the steps change.

- `weekly-review.md` — audit stale sources, missing receipts, and conflicting decisions
- `ingest-source.md` — take a URL, scrape it with Firecrawl, save a `sources/` receipt, and create or update notes
- `crimson-circle-lookup.md` — look up New Sentience Magazine and official Shoud transcripts with Firecrawl before a general web search; official YouTube excerpts (with official captions) when the user names a specific video
- `ask-tessera.md` — answer a question from the brain, with Firecrawl as the fallback
- `import-chatgpt.md` — parse `raw/chatgpt-export/conversations.json` without altering the raw files
- `adamus-channel-pull.py` and `adamus-channel-convert.py` — resumable yt-dlp caption pull and caption-to-markdown converter for the official @AdamusSaintGermain channel (paths are the 2026-11-27 working paths under [local path] edit before reuse). Output is private ([[RULES]]).
