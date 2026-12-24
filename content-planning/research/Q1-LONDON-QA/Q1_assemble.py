"""Build the London Q1 input and decisions from the completed local checkpoints."""
from collections import Counter
from datetime import datetime, timezone
import json
import re
import unicodedata

from Q1_coordinates import footprint_point, ngr_to_wgs84
from Q1_extract import BASE, OUT, PLANNING, digest, save

ALIASES = {
    "0002": ["Cathedral Church of St Paul"],
    "0008": ["London Mithraeum Bloomberg SPACE", "Temple of Mithras, Walbrook"],
    "0011": ["Houses of Parliament", "Palace of Westminster and Big Ben"],
    "0012": ["The Collegiate Church of St Peter"],
    "0019": ["The Royal Institution", "Royal Institution of Great Britain"],
    "0024": ["Petrie Museum of Egyptian and Sudanese Archaeology"],
    "0028": ["Two Rooms", "Two Rooms at JW3"],
    "0029": ["Victoria and Albert Museum", "V&A South Kensington"],
    "0036": ["Leighton House Museum"],
    "0041": ["IWM London"],
    "0045": ["The Water House, Lloyd Park"],
    "0047": ["Museum of London Docklands"],
    "0050": ["Kew Gardens"],
}

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def normalize(value):
    text = unicodedata.normalize("NFKC", value).casefold().replace("’", "'")
    return re.sub(r"\s+", " ", text.strip())

def check_point(row):
    loc, source = row["location"], row["location_source"]
    assert 51.3 < loc["lat"] < 51.8 and -0.5 < loc["lon"] < 0.4, row["entry_id"]
    assert loc["point_type"] in {"location", "waypoint"}
    if "ngr" in loc:
        assert all(loc[key] == value for key, value in ngr_to_wgs84(loc["ngr"]).items())
    if "vertices" in source:
        assert footprint_point(source["vertices"]) == (loc["lat"], loc["lon"], source["method"])

def build():
    scope = read(OUT / "scope_ids.json")
    evidence = read(OUT / "extracted-evidence.json")
    assert evidence["base_commit"] == BASE
    for path, sha in evidence["input_files"].items():
        assert digest(PLANNING / path) == sha, f"Source changed: {path}"
    batches = sorted(OUT.glob("Q1_BATCH-*.json"))
    rows = {}
    batch_for = {}
    for batch in batches:
        payload = read(batch)
        assert payload["base_commit"] == BASE
        for eid, row in payload["entries"].items():
            assert eid not in rows and eid == row["entry_id"]
            rows[eid], batch_for[eid] = row, batch.name
    assert sorted(rows) == scope and len(scope) == 51 and "PLACE-0027" not in scope
    original = read(PLANNING / "04_CANDIDATES.json")
    candidates = {row["id"]: row for row in original["entries"]}
    assert sorted(candidates) == scope
    catalog = {"schema_version": 1, "scopes": [dict(original["scopes"][0], entry_ids=scope)], "sources": [], "entries": []}
    findings = {"schema_version": 1, "findings": []}
    review = {"schema_version": 1, "stage": "Q1", "scope_ids": scope, "results": [],
              "systemic_findings": [], "input_sha256": "0"*64}
    names = {}
    points = {}
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for eid in scope:
        row = rows[eid]
        check_point(row)
        code = eid[-4:]
        loc = row["location"]
        point = loc["lat"], loc["lon"]
        points.setdefault(point, []).append(eid)
        entry = dict(candidates[eid])
        if code == "0047":
            entry["name"] = entry["name_local"] = "London Museum Docklands"
        if "catalog_name" in row:
            entry["name"] = entry["name_local"] = row["catalog_name"]
            entry["name_he"] = row["catalog_name_he"]
        used = {normalize(entry["name"])}
        aliases = []
        for alias in ALIASES.get(code, []):
            key = normalize(alias)
            if key not in used:
                aliases.append(alias)
                used.add(key)
        for key in used | {normalize(entry["name_he"])}:
            assert key not in names or names[key] == eid, (eid, key, names.get(key))
            names[key] = eid
        sources = []
        for number, source in enumerate([row["location_source"], *row["additional_sources"]], 1):
            ref = f"Q1-{code}-S{number}"
            sources.append(ref)
            catalog["sources"].append({"id": ref, **{key: source[key] for key in ("url", "checked_at", "verified_claim")}})
        passing = row["status"] == "pass"
        gap = "לא אומתה נקודת כניסה או גישה. יש לבדוק לפני ניתוב או ביקור."
        if code == "0048":
            gap += " המצפה בסגירה זמנית לפי RMG. יש לבדוק את מועדי הפתיחה לפני ביקור."
        entry.update(aliases=aliases, area=row["area"], source_refs=sources,
                     location={**{key: loc[key] for key in ("lat", "lon", "point_type", "accuracy")}, "source_ref": sources[0]},
                     research_status="partial", gaps=[gap],
                     last_verified=row["location_source"]["checked_at"] if passing else None)
        assert entry["kind"] == "place" and entry["publication_status"] == "draft"
        assert entry["implementation_status"] == "missing" and entry["path"] == f"01-Destination/{eid}.md"
        catalog["entries"].append(entry)
        links = [row["location_source"]["url"], *(s["url"] for s in row["additional_sources"])]
        locator = f"{batch_for[eid]} #{eid}"
        evidence_note = f"{locator}. {row['note']} " + " ".join(dict.fromkeys(links))
        result = dict(entry_id=eid, status=row["status"], evidence=evidence_note)
        if row["depends_on"]:
            result["depends_on"] = row["depends_on"]
        review["results"].append(result)
        findings["findings"].append(dict(
            finding_id=f"Q1-{code}-INDEX",
            entry_id=eid, base_commit=BASE, gate="Q1", severity="info" if passing else "major",
            evidence=evidence_note, expected="Identified London place and attributable representative site point.",
            observed=f"{row['category']}. {row['note']}",
            status="verified" if passing else "open",
            resolution=f"Index location accepted at {loc['lat']}, {loc['lon']} ({loc['point_type']})." if passing else None,
            verified_at=now if passing else None,
        ))
    assert [group for group in points.values() if len(group) > 1] == [["PLACE-0019", "PLACE-0020"]]
    assert set(row["entry_id"] for row in review["results"] if row["status"] != "pass") == {
        finding["entry_id"] for finding in findings["findings"]
        if finding["severity"] in {"critical", "major"} and finding["status"] == "open"}
    (PLANNING / "04_CATALOG.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    save("Q1_FINDINGS.json", findings)
    save("Q1_REVIEW.json", review)
    print(Counter(row["status"] for row in review["results"]))

if __name__ == "__main__":
    build()
