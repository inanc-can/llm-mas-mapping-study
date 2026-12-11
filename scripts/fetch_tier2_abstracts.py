"""Fetch abstracts for the Tier-2 snowball candidates (screening/tier2/tier2_candidates.csv).

Source order: Semantic Scholar batch lookup by DOI, OpenAlex by DOI (batches of 50), then OpenAlex
title search for the remaining rows. Results are saved after each stage, and a rerun skips rows already found. Writes
screening/tier2/tier2_abstracts.csv (t2_id, abstract, abstract_source). No API key needed.
"""
import csv, json, re, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "screening/tier2/tier2_candidates.csv"
OUT = ROOT / "screening/tier2/tier2_abstracts.csv"
UA = {"User-Agent": "mapping-study-replication/1.0"}

def get(url, data=None):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=data, headers={**UA, **({"Content-Type": "application/json"} if data else {})})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:
            time.sleep(2 * (attempt + 1))
    return None

def inv(ix):
    if not ix: return ""
    pos = sorted((p, w) for w, ps in ix.items() for p in ps)
    return " ".join(w for _, w in pos)

norm = lambda t: re.sub(r"[^a-z0-9]", "", (t or "").lower())

rows = list(csv.DictReader(open(SRC)))
todo = [r for r in rows if not r["prior_status"]]
res = {}
if OUT.exists():
    for r in csv.DictReader(open(OUT)):
        if r["abstract"]: res[r["t2_id"]] = (r["abstract"], r["abstract_source"])

def save():
    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["t2_id", "abstract", "abstract_source"])
        for r in todo:
            a, s_ = res.get(r["t2_id"], ("", "none"))
            w.writerow([r["t2_id"], " ".join(a.split()), s_])
    print(f"saved: {len(res)} of {len(todo)}", flush=True)

# 1. Semantic Scholar batch by DOI
miss = [r for r in todo if r["t2_id"] not in res and r["doi"]]
for i in range(0, len(miss), 400):
    chunk = miss[i:i + 400]
    d = get("https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract",
            json.dumps({"ids": ["DOI:" + r["doi"] for r in chunk]}).encode())
    for r, p in zip(chunk, d or []):
        if p and p.get("abstract"): res[r["t2_id"]] = (p["abstract"], "semanticscholar")
    time.sleep(3)
save()
# 2. OpenAlex by DOI
miss = [r for r in todo if r["t2_id"] not in res and r["doi"]]
for i in range(0, len(miss), 50):
    chunk = miss[i:i + 50]
    f = "doi:" + "|".join(urllib.parse.quote(r["doi"], safe="/.:") for r in chunk)
    d = get(f"https://api.openalex.org/works?filter={f}&per-page=50&select=doi,abstract_inverted_index")
    for w in (d or {}).get("results", []):
        doi = (w.get("doi") or "").lower().replace("https://doi.org/", "")
        a = inv(w.get("abstract_inverted_index"))
        for r in chunk:
            if r["doi"] == doi and a: res[r["t2_id"]] = (a, "openalex")
    time.sleep(0.2)
save()
# 3. OpenAlex by title
for n, r in enumerate([r for r in todo if r["t2_id"] not in res], 1):
    q = urllib.parse.quote(r["title"][:200])
    d = get(f"https://api.openalex.org/works?search={q}&per-page=3&select=title,abstract_inverted_index")
    for w in (d or {}).get("results", []):
        if norm(w.get("title"))[:50] == norm(r["title"])[:50] and w.get("abstract_inverted_index"):
            res[r["t2_id"]] = (inv(w["abstract_inverted_index"]), "openalex-title"); break
    if n % 50 == 0: save()
    time.sleep(0.15)
save()
print(f"{len(todo)} to screen; abstracts found: {len(res)}; missing: {len(todo) - len(res)}")

# 4. arXiv API for rows still missing: arXiv DOIs by id list, other rows by exact-title search
import xml.etree.ElementTree as ET
NS = {"a": "http://www.w3.org/2005/Atom"}
def arxiv(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return ET.fromstring(r.read())
        except Exception:
            time.sleep(10 * (attempt + 1))
    return None
miss = [r for r in todo if r["t2_id"] not in res]
ids = {r["doi"].split("arxiv.")[-1]: r for r in miss if r["doi"].startswith("10.48550/arxiv.")}
keys = list(ids)
for i in range(0, len(keys), 50):
    root = arxiv("http://export.arxiv.org/api/query?max_results=50&id_list=" + ",".join(keys[i:i + 50]))
    for e in (root.findall("a:entry", NS) if root is not None else []):
        aid = e.find("a:id", NS).text.rsplit("/", 1)[-1].split("v")[0]
        s_ = e.find("a:summary", NS)
        if aid in ids and s_ is not None and s_.text: res[ids[aid]["t2_id"]] = (s_.text, "arxiv")
    time.sleep(4)
save()
for r in [r for r in todo if r["t2_id"] not in res and not r["doi"]]:
    t = re.sub(r"[^\w\s]", " ", r["title"]).split()
    q = urllib.parse.quote("ti:\"" + " ".join(t[:12]) + "\"")
    root = arxiv(f"http://export.arxiv.org/api/query?max_results=3&search_query={q}")
    for e in (root.findall("a:entry", NS) if root is not None else []):
        if norm(e.find("a:title", NS).text)[:50] == norm(r["title"])[:50]:
            res[r["t2_id"]] = (e.find("a:summary", NS).text, "arxiv-title"); break
    time.sleep(3.5)
save()
print(f"after arXiv: abstracts found: {len(res)}; missing: {len(todo) - len(res)}")
