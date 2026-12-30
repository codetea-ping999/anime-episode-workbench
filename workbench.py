"""Offline source catalog and staged anime episode review planner."""
from __future__ import annotations
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys
ROOT=Path(__file__).resolve().parent
IDS={"sd-scripts","flux","hunyuanvideo","moore-animateanyone","animeinbet","style2paints","synfig","video2x","olive"}
ROLES={"identity","motion","inbetween","color","assembly","post","edit"}
PROFILES={
    "key-art":["sd-scripts","flux"],
    "controlled-2d":["style2paints","synfig","olive"],
    "generated-motion":["flux","hunyuanvideo","olive"],
    "pose-motion":["flux","moore-animateanyone","olive"],
    "research-inbetween":["animeinbet","style2paints","synfig"],
    "postproduction":["video2x","olive"],
}
PURPOSES={"research","personal","commercial"}
SHA=re.compile(r"[0-9a-f]{40}")
REPO=re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
class InvalidCatalog(ValueError):pass
def need(ok,msg):
    if not ok:raise InvalidCatalog(msg)
def safe_path(p):
    return isinstance(p,str) and bool(p) and not PurePosixPath(p).is_absolute() and all(x not in ("",".","..") and re.fullmatch(r"[A-Za-z0-9_.-]+",x) for x in p.split("/"))
def validate(data):
    need(isinstance(data,dict) and data.get("schema")==1,"invalid schema")
    need(isinstance(data.get("reviewed_at_utc"),str) and data["reviewed_at_utc"].endswith("+00:00"),"missing UTC timestamp")
    items=data.get("items");need(isinstance(items,list) and len(items)==9,"expected nine items")
    ids=set();repos=set()
    for r in items:
        need(isinstance(r,dict),"invalid record")
        for k in ("id","role","repo","url","branch","commit","readme","purpose_en","purpose_ja","runtime_en","runtime_ja","rights_en","rights_ja","verification"):
            need(isinstance(r.get(k),str) and r[k].strip() and not any(ord(c)<32 for c in r[k]),"invalid "+k)
        need(r["id"] in IDS and r["id"] not in ids and r["role"] in ROLES,"invalid identifier/role")
        need(REPO.fullmatch(r["repo"]) and r["repo"].lower() not in repos and all(x not in (".","..") for x in r["repo"].split("/")),"invalid repo")
        need(r["url"]=="https://github.com/"+r["repo"],"invalid URL")
        need(SHA.fullmatch(r["commit"]) and safe_path(r["readme"]),"invalid ref")
        if r["id"]=="animeinbet":
            need(r.get("license") is None and r.get("license_path") is None and "non-commercial" in r["rights_en"] and "CC BY-NC-SA" in r["rights_en"],"AnimeInbet rights uncertainty")
        else:
            need(isinstance(r.get("license"),str) and bool(r["license"]) and safe_path(r.get("license_path")),"invalid license ref")
        if r["id"]=="flux":need("schnell" in r["rights_en"] and "non-commercial" in r["rights_en"],"FLUX rights missing")
        if r["id"]=="hunyuanvideo":need(r["license"]=="NOASSERTION" and all(x in r["rights_en"] for x in ("territory","EU/UK/South Korea")),"Hunyuan territory rights missing")
        need(type(r.get("archived")) is bool and r["verification"]=="metadata-readme-license-only","invalid verification")
        rel=r.get("latest_stable_release")
        if rel is not None:
            need(isinstance(rel,dict) and isinstance(rel.get("tag_name"),str) and re.fullmatch(r"[A-Za-z0-9_.-]+",rel["tag_name"]),"invalid release tag")
            need(rel.get("prerelease") is False and isinstance(rel.get("commit"),str) and SHA.fullmatch(rel["commit"]),"invalid release commit")
            need(rel.get("html_url")==r["url"]+"/releases/tag/"+rel["tag_name"],"invalid release URL")
        ids.add(r["id"]);repos.add(r["repo"].lower())
    need(ids==IDS,"unexpected items")
    return data
def load():return validate(json.loads((ROOT/"sources.lock.json").read_text(encoding="utf-8")))
def plan(data,profile,purpose="personal",additions=()):
    need(profile in PROFILES,"unknown profile");need(purpose in PURPOSES,"unknown purpose")
    names=list(dict.fromkeys(PROFILES[profile]+list(additions)));idx={r["id"]:r for r in data["items"]}
    need(all(n in idx for n in names),"unknown component")
    selected=[];notes=["Metadata-only plan; no tool execution, inference, license approval or compatibility proof.","Use original or authorized materials and separately reviewed local environments. See docs/VALIDATION.md."]
    for i in names:
        r=idx[i];state="requires-rights-and-runtime-review"
        if i=="animeinbet":
            state="link-reference-only" if purpose=="commercial" else "noncommercial-research-candidate"
            notes.append("AnimeInbet code non-commercial; dataset CC BY-NC-SA, weight conditions separate.")
        if i=="flux" and purpose=="commercial":
            state="choose-exact-checkpoint-and-license"
            notes.append("FLUX schnell and dev have different licenses; dev commercial inference is not authorized by this plan.")
        if i=="hunyuanvideo":
            state="territory-license-and-vram-gate"
            notes.append("Original 129-frame runs reported 45–60 GB peak VRAM; Tencent community terms reviewed, not accepted on user's behalf.")
        if i=="olive":notes.append("Olive README lists alpha/unstable builds; preserve source and test export.")
        if i=="video2x":notes.append("Video2X Vulkan/AVX2 requirements; verify backend and checkpoint terms.")
        root=r["url"]+"/blob/"+r["commit"]+"/"
        selected.append(dict(id=i,role=r["role"],repo=r["repo"],readme=root+r["readme"],license_ref=root+r["license_path"] if r["license_path"] else None,review_state=state,runtime="not-tested",rights=r["rights_en"]))
    return dict(profile=profile,purpose=purpose,mode="review-only-no-execution",components=selected,notes=notes)
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="command",required=True);s.add_parser("validate");s.add_parser("list")
    a=s.add_parser("plan");a.add_argument("--profile",choices=sorted(PROFILES),required=True);a.add_argument("--purpose",choices=sorted(PURPOSES),default="personal");a.add_argument("--add",action="append",default=[])
    args=p.parse_args(argv)
    try:
        data=load()
        if args.command=="validate":print("PASS: nine source records; metadata and rights notes only.");return 0
        result=data["items"] if args.command=="list" else plan(data,args.profile,args.purpose,args.add)
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except (ValueError,TypeError,KeyError,OSError) as e:print("Catalog error:",e,file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
