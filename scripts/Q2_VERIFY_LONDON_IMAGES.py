#!/usr/bin/env python3
"""Inventory Commons candidates and cache deterministic metadata requests, without image downloads."""
import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "content-planning/research"
CACHE = RESEARCH / "Q2-IMAGE-METADATA/cache"
GAPS = {7, 16, 19, 24, 26, 28, 29, 32, 34, 40, 45, 52}
API = "https://commons.wikimedia.org/w/api.php"
EXTRA = {
    24: ["Petrie Museum, UCL 01.JPG"],
    28: ["The JW3 Centre on Finchley Road - geograph.org.uk - 5300238.jpg"],
    32: ["Royal Geographical Society, Exhibition Road Entrance.jpg"],
    40: ["Lambeth Palace Thames.jpg", "Lambeth Palace gatehouse 2025-06-27.jpg"],
    52: ["Lambeth Palace Library 2021.jpg"],
}

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)

def api(params):
    query = {"action": "query", "format": "json", "formatversion": 2, **params}
    url = API + "?" + urllib.parse.urlencode(sorted(query.items()))
    key = hashlib.sha256(url.encode()).hexdigest()[:20]
    path = CACHE / (key + ".json")
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))["response"], path.name
    request = urllib.request.Request(url, headers={"User-Agent": "LondonResearchAudit/1.0 (https://github.com/sagivba/my_london)"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    if "error" in data:
        raise RuntimeError(data["error"])
    write_json(path, {"url": url, "retrieved_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "response": data})
    return data, path.name

def inventory(catalog=None):
    if catalog is None:
        catalog = json.loads((ROOT / "content-planning/04_CATALOG.json").read_text(encoding="utf-8"))
    places = {p["id"]: p for p in catalog["entries"] if p["kind"] == "place"}
    candidates = {i: {} for i in places}
    for report in sorted(RESEARCH.glob("Q2-IMAGES-LONDON*.md")):
        suffix = report.stem.removeprefix("Q2-IMAGES-LONDON-")
        if suffix not in {"01", "02", "03", "04", "05", "05-1", "GAPS-06-1"}:
            continue
        current = None
        for lineno, line in enumerate(report.read_text(encoding="utf-8").splitlines(), 1):
            heading = re.match(r"## PLACE-(\d{4})", line)
            if heading:
                current = "PLACE-" + heading.group(1)
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.split("|")[1:-1]]
            if suffix == "01":
                if not cells[0].isdigit() or not current:
                    continue
                place, title = current, cells[2]
            else:
                match = re.match(r"(PLACE-\d{4})", cells[0])
                if not match:
                    continue
                place = match.group(1)
                index = 3 if suffix == "03" else 2 if suffix in {"04", "05", "05-1"} else 1
                title = cells[index]
            title = title.strip("`").replace("_", " ")
            match = re.match(r"(.+?\.(?:jpe?g|png|tiff?))(?:\s|$)", title, re.I)
            if match:
                candidates[place].setdefault(match.group(1), []).append(f"{report.name}:{lineno}")
    for no, titles in EXTRA.items():
        for title in titles:
            candidates[f"PLACE-{no:04}"].setdefault(title, []).append("Alternative explicitly named in source reports")
    assert len(places) == 51 and set(candidates) == set(places)
    return places, candidates

def metadata(titles):
    data, cache = api({"titles": "|".join("File:" + t for t in titles), "prop": "imageinfo",
                       "iiprop": "url|size|extmetadata|sha1|mime|timestamp", "redirects": 1})
    query = data["query"]
    aliases = {x["from"]: x["to"] for kind in ("normalized", "redirects") for x in query.get(kind, [])}
    pages = {p["title"]: p for p in query["pages"]}
    result = {}
    for title in titles:
        key = "File:" + title
        while key in aliases and aliases[key] != key:
            key = aliases[key]
        result[title] = {"page": pages.get(key), "cache": cache}
    return result

def main():
    places, candidates = inventory()
    # No discovery outside the frozen gaps. Search only the single ID lacking a file candidate.
    if not candidates["PLACE-0016"]:
        result, cache = api({"list": "search", "srnamespace": 6, "srsearch": '"Courtauld Gallery" filetype:bitmap', "srlimit": 10})
        for item in result["query"]["search"]:
            title = item["title"].removeprefix("File:")
            candidates["PLACE-0016"][title] = ["Commons search cache " + cache]
    write_json(CACHE.parent / "inventory.json", candidates)
    titles = sorted({t for rows in candidates.values() for t in rows})
    out = {}
    for i in range(0, len(titles), 8):
        batch = titles[i:i+8]
        out.update(metadata(batch))
        write_json(CACHE.parent / "metadata.json", out)
        print(f"Metadata: {len(out)}/{len(titles)}", flush=True)
    recent = "Inside the Courtauld Institute art gallery - geograph.org.uk - 7326821.jpg"
    candidates["PLACE-0016"][recent] = ["Commons targeted search cache ae999a16f1e974ae9644.json"]
    out.update(metadata([recent]))
    write_json(CACHE.parent / "inventory.json", candidates)
    write_json(CACHE.parent / "metadata.json", out)
    print(f"Places: {len(places)}, titles: {len(out)}, gaps: {len(GAPS)}")

if __name__ == "__main__":
    main()
