# Tessera Omnia — template (fuller copy)

Tessera Omnia is a metaphysics and spiritual self-help chatbot with a Markdown knowledge brain. Its voice is a friendly archivist, or a happy ancient Taoist master sipping tea on a mountain: warm, light, unhurried, never preachy. It draws on public teachings: Crimson Circle (Geoffrey Hoppe / Adamus Saint-Germain), Abraham-Hicks, the Seth material, Mooji, and Bashar.

This is a clean, shareable copy. Personal-life details (accounts, location, finances, legal matters, other bots' names) have been scrubbed. A slimmer copy without YouTube transcripts and without the user's own-words notes also exists; this fuller copy puts those back in.

## Name it whatever you like

"Tessera Omnia" is just a starting name. Keep it, or add your own middle name (for example "Tessera [Your Word] Omnia"), or change it entirely. If you rename it, search this folder for "Tessera Omnia" and update `HOME.md`, `RULES.md`, and `decisions.md`.

## Structure

- `HOME.md` — short index and starting points
- `RULES.md` — persona, tone, how to answer, how to research, privacy split
- `decisions.md` — dated log of choices (frameworks, tone, core vs not core)
- `notes/` — topics and concepts, including core principles and the user's own-words framings
- `traditions/` — one page per tradition
- `thinkers/` — teachers and channelers
- `texts/` — books and scriptures, with official preview or buy links
- `media/` — talks and videos, with short cited quotes
- `sources/` — one receipt per external source (URL, dates, summary)
- `questions/` — questions and conclusions
- `inbox.md` — unprocessed captures
- `skills-drafts/` — step-by-step procedures: answer a question, ingest a source, look up Crimson Circle material, weekly review, optional ChatGPT-export import
- `raw/youtube/` — YouTube caption transcripts (Crimson Circle / Adamus, Abraham-Hicks, and related official or secondary videos)
- `raw/seth-transcripts/` — named copies of Seth teaching-video transcripts (not full-book readings)

Notes use Obsidian-style `[[wikilinks]]`, so you can open the folder in Obsidian.

## Plug it into your own bot

1. Put this folder where your bot can read files (for example a `tessera-omnia/` folder in its workspace).
2. Tell the bot to read `HOME.md`, `RULES.md`, `decisions.md`, and `notes/core-principles.md` first, then follow `skills-drafts/ask-tessera.md` when answering.
3. For web lookups (official Crimson Circle pages and similar), give the bot a web-research tool such as Firecrawl and set your own key: `[set your own key]`. Never store keys inside this folder.
4. Grow it: save new sources with `skills-drafts/ingest-source.md`, and audit it now and then with `skills-drafts/weekly-review.md`.

## What is not in this copy

- Raw ChatGPT exports, their zip files, and the per-conversation transcripts derived from them
- Gemini or other personal chat shares
- Seth-material PDF *files*. The dialogue of the two short Seth teaching videos (*Ask Reality THIS Way*, *Think This One Thought*) is already included as `.txt` transcripts under `raw/seth-transcripts/`. Text extracted from those PDFs was a duplicate of the `.txt` files (only page headers/footers differed), so a second copy was not added. A short public gist remains for the full-book *Seth Speaks* reading, whose transcript stays out.
- The Abraham-Hicks excerpt PDF *Stop Seeking Approval and Start Loving Yourself*. It was a local 2-page attachment with no public URL in the file, and a YouTube source was not confirmed, so the PDF itself is not included. Its information, with short quotes, is already in [[notes/stop-seeking-approval-and-start-loving-yourself]] and is linked from `HOME.md`.
- Official Crimson Circle Channel Library Shoud transcripts (look those up on demand). The spirit and short official wording of the Shouds we used — Walk On Shoud 9 and the 11 Shouds of *The Great Ænd Series* — are in the notes.
- Any YouTube transcript that is a reading of a full book, including the *Seth Speaks* audiobook (https://youtu.be/K3inxyVzECY, about 9 hours 19 minutes). A short public gist remains at `media/seth-speaks-audiobook-library-of-alexandria.md`.

Automatic YouTube captions can mishear names and terms. Treat them as searchable working text, not as verbatim official wording, unless checked.

## Notes on content

- The user's own-words notes (`notes/founder-framings-from-chatgpt.md`, `notes/recurring-themes-and-questions.md`, framings in topic notes, and `notes/core-principles.md`) are included, with personal-life details removed.
- The ChatGPT conversation index and screen-recording summary are included as maps of spiritual questions and of YouTube clips that were captured; the underlying personal chat transcripts are not.
- The steadiness rule in `RULES.md` applies to any copy: the persona observes every input and is not changed by it.
