import json, subprocess, time, urllib.request, urllib.error, sys, os
from pathlib import Path
YT="[local path]"
raw=Path("[local path]"); raw.mkdir(exist_ok=True)
ids=[x["id"] for x in json.load(open("[local path]"))]
seen=set(); order=[]
for i in ids:
    if i not in seen: seen.add(i); order.append(i)
def log(*a):
    print(time.strftime("%H:%M:%S"),*a,flush=True)
def pick(info):
    subs=info.get("subtitles") or {}
    auto=info.get("automatic_captions") or {}
    for k in subs:
        if k.startswith("en"):
            return "manual",k,subs[k]
    for k in ("en-orig","en"):
        if k in auto: return "auto",k,auto[k]
    for k in auto:
        if k.startswith("en"): return "auto",k,auto[k]
    return None,None,None
def fetch(url):
    delay=15
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            log("  http",e.code,"retry in",delay)
            time.sleep(delay); delay*=2
        except Exception as e:
            log("  err",e); time.sleep(10)
    return None
for n,vid in enumerate(order,1):
    ij=raw/f"{vid}.info.json"; cj=raw/f"{vid}.json3"; meta=raw/f"{vid}.capmeta.json"
    if meta.exists(): continue
    if not ij.exists():
        for attempt in range(14):
            p=subprocess.run([YT,"-J","--no-warnings","--extractor-args","youtube:player_client=android_vr",f"https://www.youtube.com/watch?v={vid}"],capture_output=True,text=True,timeout=120)
            if p.returncode==0 and p.stdout.strip():
                ij.write_text(p.stdout); break
            log(vid,"info fail",p.stderr.strip()[-120:]); time.sleep(min(240,40*(attempt+1)))
        time.sleep(4)
    if not ij.exists():
        log(n,vid,"GAVE UP info"); continue
    info=json.load(open(ij))
    kind,lang,fmts=pick(info)
    result={"id":vid,"kind":kind,"lang":lang}
    if kind:
        j3=[f for f in fmts if f.get("ext")=="json3"]
        if j3:
            data=fetch(j3[0]["url"])
            if data:
                cj.write_bytes(data); result["saved"]=True
            else: result["saved"]=False
            time.sleep(4)
    meta.write_text(json.dumps(result))
    log(n,len(order),vid,kind,lang,result.get("saved"))
log("DONE")
