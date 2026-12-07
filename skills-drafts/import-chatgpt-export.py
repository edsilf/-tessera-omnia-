#!/usr/bin/env python3
"""Parse a ChatGPT export folder (split conversations-NNN.json) into markdown transcripts.

Usage:
  python3 import-chatgpt-export.py /path/to/export-1
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("local time")
SKIP_CONTENT_TYPES = {"thoughts", "reasoning_recap"}
EMAIL_RE = re.compile(r"\b[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}\b", re.I)
SECRET_RE = re.compile(r"\b(sk-[A-Za-z0-9]{16,}|sk-proj-[A-Za-z0-9\-_]{16,}|ghp_[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9\-._~+/]+=*)")


def load_conversations(export_dir: Path) -> list[dict]:
    shards = sorted(export_dir.glob("conversations-[0-9][0-9][0-9].json"))
    single = export_dir / "conversations.json"
    paths = shards or ([single] if single.exists() else [])
    if not paths:
        raise SystemExit(f"No conversations-NNN.json or conversations.json in {export_dir}")
    convs: list[dict] = []
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            convs.extend(data)
        elif isinstance(data, dict) and "conversations" in data:
            convs.extend(data["conversations"])
        else:
            raise SystemExit(f"Unexpected shape in {path.name}: {type(data)}")
    return convs


def _to_epoch_seconds(ts):
    if ts is None or ts is False:
        return None
    try:
        val = float(ts)
    except (TypeError, ValueError):
        return None
    # ns / us / ms -> seconds
    if val > 1e17:
        val /= 1e9
    elif val > 1e14:
        val /= 1e6
    elif val > 1e12:
        val /= 1e3
    # plausible unix seconds: 2000 through 2100
    if val < 946684800 or val > 4102444800:
        return None
    return val


def fmt_ts(ts) -> str:
    val = _to_epoch_seconds(ts)
    if val is None:
        return ""
    return datetime.fromtimestamp(val, TZ).strftime("%Y-%m-%d %H:%M %Z")


def fmt_date(ts) -> str:
    val = _to_epoch_seconds(ts)
    if val is None:
        return "undated"
    return datetime.fromtimestamp(val, TZ).strftime("%Y-%m-%d")


def slugify(text: str, maxlen: int = 60) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return (text or "untitled")[:maxlen].strip("-")


def redact(text: str) -> tuple[str, int]:
    n = 0

    def sub_email(m):
        nonlocal n
        n += 1
        return "[redacted-email]"

    def sub_secret(m):
        nonlocal n
        n += 1
        return "[redacted-secret]"

    text = EMAIL_RE.sub(sub_email, text)
    text = SECRET_RE.sub(sub_secret, text)
    return text, n


def linear_path(conv: dict) -> list[dict]:
    mapping = conv.get("mapping") or {}
    node_id = conv.get("current_node")
    chain: list[dict] = []
    seen: set[str] = set()
    while node_id and node_id not in seen:
        seen.add(node_id)
        node = mapping.get(node_id)
        if not isinstance(node, dict):
            break
        chain.append(node)
        node_id = node.get("parent")
    chain.reverse()
    return chain


def extract_parts(content: dict) -> tuple[str, list[str]]:
    """Return (visible text, attachment notes)."""
    if not isinstance(content, dict):
        return "", []
    ctype = content.get("content_type")
    if ctype in SKIP_CONTENT_TYPES:
        return "", []
    notes: list[str] = []
    chunks: list[str] = []
    for part in content.get("parts") or []:
        if isinstance(part, str):
            if part.strip():
                chunks.append(part)
        elif isinstance(part, dict):
            pct = part.get("content_type")
            if pct == "audio_transcription":
                text = (part.get("text") or "").strip()
                if text:
                    direction = part.get("direction")
                    label = "voice in" if direction == "in" else "voice out" if direction == "out" else "voice"
                    chunks.append(f"[{label}] {text}")
            elif pct == "audio_asset_pointer":
                notes.append("audio clip (raw file not always present in this export)")
            elif pct == "real_time_user_audio_video_asset_pointer":
                notes.append("voice-mode audio/video pointer")
            elif pct == "image_asset_pointer":
                notes.append("image")
            else:
                # sometimes a part is a text dict
                if part.get("text"):
                    chunks.append(str(part["text"]))
                elif pct:
                    notes.append(str(pct))
    return "\n".join(chunks).strip(), notes


def message_text(msg: dict) -> tuple[str, list[str], str]:
    content = msg.get("content") or {}
    text, notes = extract_parts(content if isinstance(content, dict) else {})
    md = msg.get("metadata") or {}
    if isinstance(md, dict):
        for att in md.get("attachments") or []:
            if isinstance(att, dict):
                name = att.get("name") or att.get("id") or "attachment"
                notes.append(f"attachment: {name}")
    role = (msg.get("author") or {}).get("role") or "unknown"
    return text, notes, role


def transcript_markdown(conv: dict) -> tuple[str, dict]:
    cid = conv.get("id") or conv.get("conversation_id") or "unknown-id"
    title = (conv.get("title") or "Untitled").strip() or "Untitled"
    created = fmt_ts(conv.get("create_time"))
    updated = fmt_ts(conv.get("update_time"))
    voice = conv.get("voice") or ""
    path = linear_path(conv)
    redactions = 0
    lines = [
        f"# {title}",
        "",
        f"- Conversation id: `{cid}`",
        f"- Created: {created or 'unknown'}",
        f"- Updated: {updated or 'unknown'}",
        f"- Voice mode: {voice or 'none'}",
        "- Source: ChatGPT export-1 (zip dated 2026-11-26)",
        "- Path: selected linear path via `current_node` (parent walk). Model thought/recap blocks omitted.",
        "",
        "## Transcript",
        "",
    ]
    n_user = n_asst = 0
    user_blobs: list[str] = []
    for node in path:
        msg = node.get("message")
        if not msg:
            continue
        text, notes, role = message_text(msg)
        if not text and not notes:
            continue
        if role in {"system", "tool"} and not text:
            continue
        when = fmt_ts(msg.get("create_time"))
        heading = {"user": "the user", "assistant": "ChatGPT"}.get(role, role)
        lines.append(f"### {heading}" + (f" — {when}" if when else ""))
        lines.append("")
        body = text or ""
        if notes and not body:
            body = "_" + "; ".join(notes) + "_"
        elif notes:
            body = body + "\n\n_" + "; ".join(notes) + "_"
        body, n = redact(body)
        redactions += n
        lines.append(body)
        lines.append("")
        if role == "user":
            n_user += 1
            if text:
                user_blobs.append(text)
        elif role == "assistant":
            n_asst += 1
    meta = {
        "id": cid,
        "title": title,
        "create_time": conv.get("create_time"),
        "update_time": conv.get("update_time"),
        "created": created,
        "updated": updated,
        "date": fmt_date(conv.get("create_time")),
        "voice": voice,
        "user_messages": n_user,
        "assistant_messages": n_asst,
        "redactions": redactions,
        "user_text": "\n".join(user_blobs),
        "starred": bool(conv.get("is_starred")),
        "archived": bool(conv.get("is_archived")),
    }
    return "\n".join(lines).rstrip() + "\n", meta


SPIRITUAL_PATTERNS = [
    r"crimson circle", r"\bshaumbra\b", r"\badamus\b", r"\btobias\b", r"\bkuthumi\b",
    r"geoffrey hoppe", r"\babraham\b", r"esther hicks", r"law of attraction",
    r"\bvortex\b", r"emotional guidance", r"\be[ -]?g[ -]?s\b", r"\bloa\b",
    r"\bseth\b", r"jane roberts", r"you create your own reality",
    r"\bmooji\b", r"\bmuji\b", r"\badvaita\b", r"\bpapaji\b", r"ramana",
    r"self-inquiry", r"self enquiry", r"\bmukti\b",
    r"\bconsciousness\b", r"manifestation", r"\brealization\b", r"enlighten",
    r"\bascension\b", r"\bmeditat", r"\bzen\b", r"\btao\b", r"gnost",
    r"alan watts", r"\bbashar\b", r"christ consciousness", r"heart consciousness",
    r"\bsoul\b", r"\bspirit", r"\bprayer\b", r"\bmantra\b", r"nada yoga",
    r"\btai chi\b", r"\bakash", r"siddhartha", r"kalabhairava", r"\bganesha\b",
    r"\basherah\b", r"\byeshua\b", r"spiritual bypass", r"divination",
    r"\btarot\b", r"\boracle\b", r"channeling", r"channeled", r"ascended master",
    r"\bmerlin\b", r"i am that i am", r"i exist", r"pinched off",
    r"better[- ]feeling", r"higher vibration", r"source energy",
    r"atma prema", r"anam cara", r"\bshoud\b",
    r"\bsolara\b", r"zhi gang sha", r"fan lao", r"light quotient",
    r"\bmonad\b", r"\bmonadic\b", r"self-love", r"self love",
    r"divine love", r"\benlightenment\b", r"innerstanding",
    r"wishing tree", r"heart breath", r"\ballowing\b", r"pure self",
    r"master self", r"siddhi", r"\bcontemplative\b", r"\bnondual",
    r"non-dual", r"\bmysticism\b", r"\bgnosis\b", r"gospel of",
    r"cut off from (wisdom|source)", r"enjoy(?:ing)? life",
]
CRYPTO_PATTERNS = [
    r"\bbitcoin\b", r"\bbtc\b", r"\bethereum\b", r"\bcrypto(?:currency)?\b",
    r"\bkraken\b", r"\bcoinbase\b", r"\bdefi\b", r"\bsolana\b",
    r"\bblockchain\b", r"\baltcoin\b",
]
LEGAL_PATTERNS = [
    r"trust law", r"\btrustee\b", r"estate plan", r"last will and testament",
    r"\bprobate\b", r"power of attorney", r"constitutional rights",
    r"conflict of interest", r"matisse academy", r"special appearance",
    r"irs\.gov", r"due process", r"preservation of rights",
]
TECH_PATTERNS = [
    r"\bryzen\b", r"\bintel\b", r"thermal paste", r"\bgpu\b", r"firefox",
    r"youtube extension", r"\bwikipedia\b", r"ai architecture",
    r"base44", r"sprite", r"\btts\b",
]

SPIRITUAL_RE = re.compile("|".join(SPIRITUAL_PATTERNS), re.I)
CRYPTO_RE = re.compile("|".join(CRYPTO_PATTERNS), re.I)
LEGAL_RE = re.compile("|".join(LEGAL_PATTERNS), re.I)

# Title-only strong cues
TITLE_LEGAL = re.compile(r"conflict of interest|wage and income|trust law|statutory employee", re.I)
TITLE_TECH = re.compile(r"thermal paste|ryzen|firefox|gpu|extensions|sprite|ai architectures|wiki brains", re.I)
TITLE_GAMES = re.compile(r"\bdnd\b|daedric|nms items|game ideas|tessera \"buddy\"|pet", re.I)
TITLE_MUSIC = re.compile(r"dj qbert|sound mastering|melodic dnb|musics final", re.I)
TITLE_SKATE = re.compile(r"skateboard|disc golf", re.I)
TITLE_CREATIVE = re.compile(r"create image|picture edit|pencil drawing|smiley|embroidery|tshirt|book design|movie idea|story \(|haiku|character customization|rainbow art|animation", re.I)


def classify(meta: dict) -> dict:
    title = meta["title"]
    blob = f"{title}\n{meta.get('user_text') or ''}"
    sp = SPIRITUAL_RE.findall(blob)
    cr = CRYPTO_RE.findall(blob)
    lg = LEGAL_RE.findall(blob)
    flags = []
    if cr:
        flags.append("crypto")
    if lg or TITLE_LEGAL.search(title):
        flags.append("legal-trust")

    # default category
    category = "other"
    subcategory = "misc"
    if TITLE_LEGAL.search(title) or (lg and not sp):
        category = "legal-trust"
        subcategory = "legal-trust"
    elif sp or re.search(r"consciousness|shaumbra|adamus|abraham|seth|zen |love and zen|spiritual|realization|enlighten", title, re.I):
        category = "spiritual"
        subcategory = "spiritual"
        if lg or cr:
            category = "mixed"
    elif TITLE_GAMES.search(title):
        subcategory = "games"
    elif TITLE_MUSIC.search(title):
        subcategory = "music"
    elif TITLE_SKATE.search(title):
        subcategory = "skate-sports"
    elif TITLE_TECH.search(title):
        subcategory = "tech"
    elif TITLE_CREATIVE.search(title):
        subcategory = "creative"
    elif re.search(r"wage and income", title, re.I):
        category = "legal-trust"
        subcategory = "tax"
        if "legal-trust" not in flags:
            flags.append("legal-trust")

    if category == "other" and not subcategory:
        subcategory = "misc"

    # Huge mixed threads that started as one topic
    if title.strip() == "Giga Sphere Explanation" and sp:
        category = "mixed"
        subcategory = "tech-to-spiritual"
    if "Wiki brains" in title:
        category = "mixed"
        subcategory = "meta-brains"
        if "legal-trust" not in flags:
            flags.append("legal-trust")
        if "crypto" not in flags and cr:
            flags.append("crypto")

    gist_source = (meta.get("user_text") or "").strip().split("\n")
    first = ""
    for line in gist_source:
        line = line.strip()
        if line.startswith("[voice"):
            # strip label
            line = re.sub(r"^\[voice[^\]]*\]\s*", "", line)
        if line:
            first = line
            break
    gist = first[:160].rstrip()
    if len(first) > 160:
        gist += "…"

    return {
        "category": category,
        "subcategory": subcategory if category == "other" else category,
        "flags": flags,
        "spiritual_hits": len(sp),
        "crypto_hits": len(cr),
        "legal_hits": len(lg),
        "gist_seed": gist,
    }


def write_transcripts(export_dir: Path) -> list[dict]:
    out_dir = export_dir / "transcripts"
    out_dir.mkdir(parents=True, exist_ok=True)
    convs = load_conversations(export_dir)
    rows = []
    used_names: set[str] = set()
    for conv in sorted(convs, key=lambda c: c.get("create_time") or 0):
        md, meta = transcript_markdown(conv)
        slug = slugify(meta["title"])
        short = (meta["id"] or "")[:8]
        fname = f"{meta['date']}-{slug}-{short}.md"
        if fname in used_names:
            fname = f"{meta['date']}-{slug}-{meta['id'][:13]}.md"
        used_names.add(fname)
        (out_dir / fname).write_text(md, encoding="utf-8")
        rel = f"raw/chatgpt-export/{export_dir.name}/transcripts/{fname}"
        clf = classify(meta)
        row = {**{k: v for k, v in meta.items() if k != "user_text"}, **clf, "transcript": rel, "filename": fname}
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("export_dir")
    ap.add_argument("--inventory", default="")
    args = ap.parse_args()
    export_dir = Path(args.export_dir).resolve()
    rows = write_transcripts(export_dir)
    inv_path = Path(args.inventory) if args.inventory else export_dir / "transcripts" / "_inventory.json"
    inv_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    cats = Counter(r["category"] for r in rows)
    flags = Counter(f for r in rows for f in r["flags"])
    print(f"wrote {len(rows)} transcripts to {export_dir / 'transcripts'}")
    print("categories", dict(cats))
    print("flags", dict(flags))
    print("redactions", sum(r["redactions"] for r in rows))
    print("inventory", inv_path)


if __name__ == "__main__":
    main()
