"""Extract only index QA evidence from the existing London reports."""
import hashlib
import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
RESEARCH = OUT.parent
PLANNING = RESEARCH.parent
BASE = "afb0ded5fbadfff81d9798a196a385458629c045"
EXPECTED = {f"PLACE-{n:04d}" for n in range(1, 53) if n != 27}
HEADING = re.compile(r"^## (PLACE-[0-9]{4})\b")
FIELD = re.compile(r"^(?:- )?(?:\*\*)?([a-z_]+):(?:\*\*)?\s*(.*)$")
KEEP = {
    "identity", "aliases", "area", "public_address", "official_url", "lat",
    "lon", "point_type", "accuracy", "location_source", "sources", "gaps",
    "proposed_status", "checked_at", "access_status",
}

def save(name, value):
    path = OUT / name
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def sections(lines):
    current = None
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            if current:
                yield current
            match = HEADING.match(line)
            current = (match[1], number, []) if match else None
        elif current:
            current[2].append((number, line))
    if current:
        yield current

def visit_fields(lines):
    current = None
    for number, line in lines:
        match = FIELD.match(line)
        if match:
            current = match[1]
        if current in KEEP and line.strip() not in ("", "---"):
            yield [number, line]

def review_fields(lines):
    keys = ("- reason:", "- נפתח בבדיקה זו:", "- סטטוס בדוח המקור:", "- **proposed_status:",
            "- lat:", "- lon:", "- מקור נקודתי:")
    return [[number, line] for number, line in lines if line.startswith(keys)]

def main():
    candidates = PLANNING / "04_CANDIDATES.json"
    baseline = json.loads(candidates.read_text(encoding="utf-8"))
    scope = baseline["scopes"][0]["entry_ids"]
    assert len(scope) == len(EXPECTED) and set(scope) == EXPECTED
    assert sorted(scope) == sorted(row["id"] for row in baseline["entries"])
    scope = sorted(scope)
    save("scope_ids.json", scope)
    reports = sorted(RESEARCH.glob("Q1-GEO-*.md")) + sorted(RESEARCH.glob("Q1-VISIT-LONDON-*.md"))
    reports += [RESEARCH / "Q1-LONDON-EVIDENCE-REVIEW.md"]
    followup = RESEARCH / "Q1-VISIT-PLACE-0048-FOLLOWUP.md"
    evidence = {entry_id: [] for entry_id in scope}
    for path in reports:
        lines = path.read_text(encoding="utf-8").splitlines()
        for entry_id, start, body in sections(lines):
            if path.name.startswith("Q1-VISIT"):
                extracted = list(visit_fields(body))
            elif path.name.startswith("Q1-GEO"):
                extracted = [[number, line] for number, line in body if line.strip() not in ("", "---")]
            else:
                extracted = review_fields(body)
            evidence[entry_id].append({"file": path.name, "line": start, "lines": extracted})
    lines = followup.read_text(encoding="utf-8").splitlines()
    evidence["PLACE-0048"].append({
        "file": followup.name, "line": 10,
        "lines": [[number, line] for number, line in enumerate(lines, 1)
                  if re.search(r"Whole site|National Grid Reference|Flamsteed House|TQ\s?38", line)],
    })
    for entry_id, rows in evidence.items():
        assert sum(row["file"].startswith("Q1-VISIT-LONDON") for row in rows) == 1, entry_id
        assert sum(row["file"] == "Q1-LONDON-EVIDENCE-REVIEW.md" for row in rows) == 1, entry_id
    save("extracted-evidence.json", {
        "base_commit": BASE,
        "input_files": {str(path.relative_to(PLANNING)): digest(path)
                        for path in [candidates, *reports, followup]},
        "geo_report_method": {path.name: path.read_text(encoding="utf-8").split("## PLACE-", 1)[0].splitlines()[8:]
                              for path in reports if path.name.startswith("Q1-GEO")},
        "entries": evidence,
    })

if __name__ == "__main__":
    main()
