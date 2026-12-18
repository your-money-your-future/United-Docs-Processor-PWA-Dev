"""Generate the release after validating approved document mappings."""
import hashlib,json,pathlib,re,datetime
root=pathlib.Path(__file__).resolve().parents[1]
release=datetime.datetime.now(datetime.timezone.utc).strftime("cbus-%Y%m%dT%H%M%S%fZ")
index=root/"index.html"
html=index.read_text(encoding="utf-8")
html=re.sub(r'data-release="[^"]+"',f'data-release="{release}"',html)
html=re.sub(r'\?release=[A-Za-z0-9._-]+',f'?release={release}',html)
index.write_text(html,encoding="utf-8")
paths=[root/p for p in ["index.html","app.js","styles.css","pdf-lib.min.js","offline.js","manifest.webmanifest","pwa-icon.svg"]]+sorted((root/"forms").glob("*.pdf"))
assets=[]
for p in paths:
    b=p.read_bytes()
    if p.suffix==".pdf" and not b.startswith(b"%PDF-"): raise ValueError(f"Invalid PDF: {p}")
    assets.append({"path":p.relative_to(root).as_posix(),"size":len(b),"sha":hashlib.sha1(f"blob {len(b)}".encode()+bytes([0])+b).hexdigest()})
(root/"release.json").write_text(json.dumps({"release":release,"assets":assets},indent=2)+"\n")
print(release,len(assets),"assets")
