# Import the ChatGPT export

Parse the user's ChatGPT export, keep spiritual and philosophical conversations in view, and write index and theme notes into the knowledge folders. Raw export files stay untouched. Derived transcripts may be written under that export's `transcripts/` folder.

A helper script lives at `skills-drafts/import-chatgpt-export.py`.

## Preconditions

- An official export zip or unzipped folder is in `raw/chatgpt-export/`
- Current layout (export-1, 2026-11-26): the zip stays in `raw/chatgpt-export/`. Extract to `raw/chatgpt-export/export-1/` (or `export-2/` for the second export). Do not move or delete the zip, and do not rename original files.
- Conversations may be a single `conversations.json` **or** split shards `conversations-000.json`, `conversations-001.json`, … as declared in `export_manifest.json` under logical file `conversations.json`. Use whatever is present.

## Steps

1. If the export is still zipped, unzip it into `raw/chatgpt-export/export-N/` without deleting the zip. Do not unzip over an earlier export's folder.
2. Do not edit, rewrite, or delete original export files under `raw/` (JSON, HTML, `file_*.dat`, etc.). Derived `transcripts/` markdown in that export folder is allowed.
3. Parse all `conversations-NNN.json` shards (or `conversations.json`). Each conversation typically has `title`, `create_time` / `update_time`, `id` / `conversation_id`, `current_node`, optional `voice`, and a `mapping` of message nodes. Walk **parent links from `current_node`** and reverse the chain to rebuild the selected linear path. (This export had no `children` arrays.) Node `message.author.role` is usually `user` or `assistant`. Text may be in `content.parts` as strings, or as dicts (`audio_transcription`, `audio_asset_pointer`, `image_asset_pointer`, `real_time_user_audio_video_asset_pointer`). Skip `thoughts` and `reasoning_recap` in readable transcripts. If the shape differs, inspect it, adapt the script, and note the actual shape in the import log.
4. Convert **every** conversation to a markdown transcript in `raw/chatgpt-export/export-N/transcripts/`: title, conversation id, created/updated timestamps in your local timezone, voice mode if any, and the linear message path. Label user turns as the user. Include voice transcriptions already present in the JSON. Redact emails and obvious secrets; mention redactions in the log.
5. Map media: identify `file_*.dat` types with magic bytes (`file` or Python). Join `conversation_asset_file_names.json` (dat name → original filename) and `library_files.json` (`file_id` + `.dat`, `origination_thread_id`, `origination_message_id`, MIME type). Note missing library files, and note voice-mode `sediment://` pointers that have transcriptions but no raw audio in the zip.
6. When unsure, prefer listing in [[notes/chatgpt-index]] with a cautious gist rather than dropping the thread. Review automatic keyword hits before publishing the index; short or off-topic spiritual-keyword hits are often false.
7. Write or update [[notes/chatgpt-index]] with title, date, category, a one-line gist, and a link to the transcript.
8. For spiritual and mixed threads, extract the user's own framings, recurring themes, and questions into `notes/` (for example [[notes/founder-framings-from-chatgpt]] and [[notes/recurring-themes-and-questions]]). Never file ChatGPT paraphrases as official framework teachings. Use `[[wikilinks]]` to traditions, thinkers, and texts. Put unverified ChatGPT claims and citations on [[notes/ask-later]].
9. Optional: write a `questions/` file from `questions/_template.md` for a major settled debate. Do not automatically create one file per conversation; the index plus theme notes plus transcripts are the default. ChatGPT replies are not the user's conclusions and are not source-backed facts until confirmed with a real `sources/` receipt.
10. After the import, write `questions/_import-log-YYYY-MM-DD.md` listing: conversation count, date range, category breakdown, new knowledge files, media inventory, redactions, and anything left in [[inbox]] for the user. Add a [[decisions]] entry. Update [[HOME]] if the current focus changed.
11. Leave original files in `raw/chatgpt-export/` exactly as they were after the necessary unzip. Keep structure ready for the next export folder (`export-2`, …).

## Audio and video

If raw audio of the user is present and not already transcribed in the JSON, note the count and whether transcription is feasible on the box (ffmpeg is typically present). Prefer the export's own `audio_transcription` parts when they exist. Do not spend hours transcribing screen recordings or unofficial YouTube rips unless the user asks.

When the user does ask to transcribe screen recordings: use `faster-whisper` or `openai-whisper` (a venv is fine if system pip is blocked), extract audio with ffmpeg to 16 kHz mono WAV, save a markdown transcript beside the conversation transcripts (`recording-*.md`), link them from [[notes/chatgpt-index]] and a summary note, and skip clips with no meaningful speech (note that). Automatic transcripts can mishear key words — flag likely typos against official wording rather than silently correcting the raw transcript. For export-1 results see [[notes/export-1-screen-recordings]].

## Do not

- Invent questions, conclusions, or sources
- Treat ChatGPT citations as already verified
- Save credentials, emails, or other secrets; redact and log
- Overwrite an existing question or note without proposing the change first, unless the user asked for a replace
- Commit or move the export zip elsewhere
- Link unauthorized full-text copies of copyrighted books that may appear in chats
