# Import log — ChatGPT export-1 (2026-11-27)

## What was imported

- A ChatGPT export was imported on 2026-11-27. The raw zip and extracted export files are not included in this template.
- Derived knowledge notes from that import are in this template; per-conversation transcripts are not.
- Format: split `conversations-000.json` (100) + `conversations-001.json` (65), not a single `conversations.json`. Also `conversation_asset_file_names.json`, `conversation_summaries.json`, `library_files.json`, `message_feedback.json`, `user.json`, `index.html`, and 363 `file_*.dat` assets.
- Conversation count imported: 165. Per-conversation transcripts are not included.
- Index: [[notes/chatgpt-index]]
- Helper script (reusable for export-2): `skills-drafts/import-chatgpt-export.py`
- Skill updated: `skills-drafts/import-chatgpt.md`
- A later export is optional and not included.

## Counts

- Conversations: **165**
- Created: **2025-02-19 to 2026-11-25** (local time)
- After review: **118 spiritual/philosophical**, **4 mixed**, and other non-spiritual threads (not listed here)

## Knowledge files written from the spiritual/mixed threads

- [[notes/chatgpt-index]]
- [[notes/founder-framings-from-chatgpt]]
- [[notes/recurring-themes-and-questions]]
- [[notes/ask-later]]
- Updates to [[notes/core-principles]], [[thinkers/mooji]], [[HOME]], [[decisions]], [[inbox]]

One `questions/` file was not created per conversation. The current brief asked for an index plus thematic notes, and for ChatGPT replies not to be treated as the user's conclusions or as official teachings. Major debates are pointed from the theme notes back to transcripts.

## Media

- 363 `.dat` files identified by magic bytes: 222 PNG, 67 JPEG, 6 GIF, 2 SVG, 24 PDF, 25 text, 1 zip/office, 16 MP4-family videos (~1.19 GB).
- No standalone audio files (no wav/mp3/ogg/webm) in this zip. Voice-mode `sediment://` wav pointers were not exported as `.dat` files; **282 of the user's voice utterances and 321 assistant voice utterances already have text transcriptions in the JSON** (17 conversations).
- The 16 videos present are phone screen recordings (1080×2220) of YouTube, X, Messages, or ChatGPT — not voice memos of the user. Five additional rainbow MP4s and several zips are listed in `library_files.json` but are missing from the zip.
- 146 of 363 dats have original filenames in `conversation_asset_file_names.json`. 357 dats match a `library_files.json` `file_id`. Conversation linkage is via `origination_thread_id` / `origination_message_id`.
- The 16 screen recordings were later transcribed on 2026-11-27 (the user asked): faster-whisper `small` on CPU in `[local path]`. **9 transcribed, 7 skipped.** See [[notes/export-1-screen-recordings]]. (This bullet originally noted that whisper was not yet installed.)


## Do not

The raw ChatGPT export and per-conversation transcripts are not included in this template.
