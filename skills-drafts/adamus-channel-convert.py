import json, re, datetime
from pathlib import Path
raw=Path("[local path]")
out=Path("this folder/raw/youtube/adamus-saint-germain/transcripts"); out.mkdir(parents=True,exist_ok=True)
def slug(t):
    t=re.sub(r"[^\w\s-]","",t.lower(),flags=re.U); t=re.sub(r"[\s_]+","-",t).strip("-")
    return t[:60].strip("-") or "video"
def ts(sec):
    sec=int(sec); h,r=divmod(sec,3600); m,s=divmod(r,60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
def clean(j):
    lines=[]
    for e in j.get("events",[]):
        if "segs" not in e: continue
        t="".join(s.get("utf8","") for s in e["segs"]).replace("\n"," ").replace("\xa0"," ")
        t=re.sub(r"\s+"," ",t).strip()
        if not t: continue
        lines.append((e.get("tStartMs",0)/1000,t))
    # dedupe rolling repeats
    res=[]
    for st,t in lines:
        if res and (t==res[-1][1] or res[-1][1].endswith(t)): continue
        if res and t.startswith(res[-1][1]): res[-1]=(res[-1][0],t); continue
        res.append((st,t))
    paras=[];cur=None
    for st,t in res:
        if cur is None: cur=[st,[t]]
        elif st-cur[0]>=30: paras.append(cur); cur=[st,[t]]
        else: cur[1].append(t)
    if cur: paras.append(cur)
    return [(ts(a)," ".join(b)) for a,b in paras]
rows=[]
for ij in sorted(raw.glob("*.info.json")):
    vid=ij.name.split(".")[0]
    info=json.load(open(ij)); meta=json.load(open(raw/f"{vid}.capmeta.json")) if (raw/f"{vid}.capmeta.json").exists() else {}
    d=info.get("upload_date") or ""
    date=f"{d[:4]}-{d[4:6]}-{d[6:]}" if d else "unknown"
    title=info.get("title",""); dur=info.get("duration") or 0
    row={"id":vid,"title":title,"date":date,"duration":ts(dur),"secs":dur,"kind":meta.get("kind"),"lang":meta.get("lang"),"saved":meta.get("saved"),"views":info.get("view_count"),"desc":(info.get("description") or "")}
    cj=raw/f"{vid}.json3"
    if cj.exists():
        paras=clean(json.load(open(cj)))
        fn=f"{date}-{slug(title)}-{vid}.md"
        body=f"""# {title}

> PRIVATE. Full transcript. Do not publish. Do not include in any public release of Tessera Omnia.

- Source: https://www.youtube.com/watch?v={vid}
- Channel: Adamus Saint-Germain (@AdamusSaintGermain), official Crimson Circle channel ([[media/adamus-saint-germain-youtube-channel]])
- Uploaded: {date}
- Length: {ts(dur)}
- Captions: YouTube {'official (uploaded)' if row['kind']=='manual' else 'automatic (speech-recognition)'} English captions, language code `{row['lang']}`. Automatic captions can mishear names and terms; do not quote from them as exact without checking.
- Retrieved: 2026-11-27 with yt-dlp
- Index: [[notes/adamus-channel-index]]

## Transcript

"""+"\n\n".join(f"**[{a}]** {b}" for a,b in paras)+"\n"
        (out/fn).write_text(body); row["file"]=fn; row["words"]=sum(len(b.split()) for a,b in paras)
    rows.append(row)
json.dump(rows,open("[local path]","w"))
print(len(rows),"rows;",sum(1 for r in rows if r.get("file")),"transcripts")
