#!/usr/bin/env python3
"""P0: derive unverified local drafts from the frozen London research corpus.

Mapping comes from the chapter metadata, never the chapter's ordinal.
Run without arguments to generate, or with --check to compare existing output.
No network, catalog updates, Q-gate decisions, or Git writes.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path("content-planning/TOP-50-INITIAL-RESEARCH.md")
CATALOG = Path("content-planning/04_CATALOG.json")
OUTPUT = Path("content-planning/drafts/05B_INITIAL_RESEARCH")
MANIFEST = "05B_MANIFEST.json"
SHARED = ("PLACE-0019", "PLACE-0020")
EXPECTED_IDS = {f"PLACE-{i:04d}" for i in range(1, 53)} - {"PLACE-0027"}
HEADING = re.compile(rb"^#{1,3} [^\r\n]+$", re.M)
CHAPTER = re.compile(rb"^### (\d{2})\. .+$")
META = re.compile(rb"^\*\*[^\r\n]+?\*\* (?:\xc2\xb7 `PLACE-\d{4}` )+\xc2\xb7 ", re.M)
ID = re.compile(rb"`(PLACE-\d{4})`")
DEFINITION = re.compile(r"^\[([^\]\n]+)\]:[ \t]+(https?://\S+)[ \t]*$", re.M)
REFERENCE = re.compile(r"\]\[([^\]\n]+)\]")
INLINE = re.compile(r"(?<!!)\[[^\]\n]+\]\((https?://[^\s)]+(?:\([^\s()]*\)[^\s)]*)*)\)")
WIKI = re.compile(r"\[\[[^\]\n]+\]\]")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique(values, label):
    counts = Counter(values)
    duplicates = sorted(key for key, count in counts.items() if count > 1)
    require(not duplicates, f"Duplicate {label}: {duplicates}")
    return set(counts)


def catalog_entries(raw):
    data = json.loads(raw)
    entries = [entry for entry in data["entries"] if entry["scope_id"] == "LONDON"]
    ids = unique((entry["id"] for entry in entries), "catalog ID")
    require(ids == EXPECTED_IDS, f"Unexpected catalog IDs: missing={sorted(EXPECTED_IDS-ids)}, extra={sorted(ids-EXPECTED_IDS)}")
    scopes = [scope for scope in data["scopes"] if scope["id"] == "LONDON"]
    require(len(scopes) == 1, "Expected one London scope")
    require(unique(scopes[0]["entry_ids"], "scope ID") == ids, "Catalog scope does not match entries")
    return {entry["id"]: entry for entry in entries}


def source_links(body, label):
    """Verify the reference and inline HTTP-link forms used in this corpus."""
    text = body.decode("utf-8")
    definitions = DEFINITION.findall(text)
    definition_ids = unique((key.casefold() for key, _ in definitions), f"reference definition in {label}")
    refs = [key.casefold() for key in REFERENCE.findall(text)]
    require(set(refs) <= definition_ids, f"Unresolved references in {label}: {sorted(set(refs)-definition_ids)}")
    require(len(re.findall(r"^\[[^\]\n]+\]:", text, re.M)) == len(definitions), f"Unsupported reference definition in {label}")
    links = INLINE.findall(text)
    require(len(definitions) + len(links) >= 2, f"Missing sources in {label}")
    require(re.search(r"^#### מקורות\b", text, re.M), f"Missing source section in {label}")
    return {"reference_definitions": len(definitions), "reference_usages": len(refs),
            "inline_http_links": len(links), "wikilinks": len(WIKI.findall(text))}


def derive(source, catalog):
    entries = catalog_entries(catalog)
    source.decode("utf-8")  # Fail before writing on invalid UTF-8.
    headings = list(HEADING.finditer(source))
    chapters = []
    files = {}
    seen_ids = []
    # Each chapter ends at the next structural heading (chapter, cluster, or appendix).
    for index, heading in enumerate(headings):
        if not heading.group().startswith(b"### "):
            continue
        number = CHAPTER.fullmatch(heading.group())
        require(number is not None, f"Unexpected chapter heading: {heading.group()!r}")
        require(index + 1 < len(headings), "Missing chapter end boundary")
        start, end = heading.start(), headings[index + 1].start()
        body = source[start:end]
        metadata = list(META.finditer(body))
        require(len(metadata) == 1, f"Expected one metadata line: {heading.group()!r}")
        meta = metadata[0]
        require(not body[heading.end()-start:meta.start()].strip(), "Metadata must immediately follow chapter heading")
        ids = tuple(item.decode() for item in ID.findall(meta.group()))
        require(len(ids) == 1 or ids == SHARED, f"Unexpected shared chapter: {ids}")
        require(set(ids) <= set(entries), f"Unknown chapter IDs: {ids}")
        seen_ids.extend(ids)
        name = f"05B_{'_'.join(ids)}.md"
        require(name not in files, f"Duplicate chapter: {ids}")
        links = source_links(body, name)
        # Only new material is a protective front matter; the body is byte-for-byte original.
        prefix = ("---\ndraft: true\nplace_ids: " + json.dumps(ids) + "\n---\n\n").encode()
        files[name] = prefix + body
        chapters.append({"file": name, "place_ids": list(ids),
                         "heading": heading.group().decode(),
                         "source_byte_range": [start, end],
                         "source_line": source.count(b"\n", 0, start) + 1,
                         "body_sha256": digest(body), "body_bytes": len(body),
                         "body_offset": len(prefix), "file_sha256": digest(files[name]),
                         "links": links})
    require(len(chapters) == 50, f"Expected 50 chapters, got {len(chapters)}")
    require(unique(seen_ids, "chapter ID") == set(entries), "Chapter coverage differs from catalog")
    require(sum(c["place_ids"] == list(SHARED) for c in chapters) == 1, "Missing shared chapter")
    unique((c["body_sha256"] for c in chapters), "chapter body")

    # Cross-check IDs against the source's own name/ID table. Ordinals are not used
    # for resolving identities or naming files, only for this consistency check.
    table = {}
    for row in source.splitlines():
        if not re.match(rb"^\| \d{2} \|", row):
            continue
        cells = row.split(b"|")
        require(len(cells) == 7, "Malformed name/ID table row")
        ids = tuple(i.decode() for i in ID.findall(cells[4]))
        require(ids not in table, f"Duplicate name/ID table row: {ids}")
        table[ids] = cells[1].strip().decode()
    require(set(table) == {tuple(c["place_ids"]) for c in chapters}, "Name/ID table differs from metadata")
    for chapter in chapters:
        require(table[tuple(chapter["place_ids"])] == chapter["heading"][4:6], "Table/chapter ordinal mismatch")
    unique((c["heading"][4:6] for c in chapters), "chapter ordinal")

    # Reassemble all source bytes from extracted bodies and untouched context.
    # The preamble, cluster headings, and common appendix stay in the source.
    parts, context, cursor = [], [], 0
    by_id = {}
    for c in chapters:
        start, end = c["source_byte_range"]
        require(start >= cursor, "Overlapping source spans")
        if cursor < start:
            context.append([cursor, start])
            parts.append(source[cursor:start])
        body = files[c["file"]][c["body_offset"]:]
        require(body == source[start:end], f"Body mismatch: {c['file']}")
        parts.append(body)
        cursor = end
        for place_id in c["place_ids"]:
            by_id[place_id] = {"file": c["file"], "catalog_name": entries[place_id]["name"],
                               "shared_body": len(c["place_ids"]) > 1}
    context.append([cursor, len(source)])
    parts.append(source[cursor:])
    require(b"".join(parts) == source, "Source reconstruction failed")
    totals = {key: sum(c["links"][key] for c in chapters) for key in chapters[0]["links"]}
    manifest = {"schema_version": 1, "purpose": "05B P0 extraction only; not Q2 approval",
                "source": {"path": SOURCE.as_posix(), "sha256": digest(source), "bytes": len(source)},
                "catalog": {"path": CATALOG.as_posix(), "sha256": digest(catalog)},
                "chapter_count": len(chapters), "place_count": len(by_id),
                "context_byte_ranges_in_source": context, "links": totals,
                "chapters": chapters, "by_place_id": by_id}
    files[MANIFEST] = (json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()
    return files, manifest


def verify_output(path, files):
    require(path.is_dir() and not path.is_symlink(), f"Missing or unsafe output: {path}")
    require({p.name for p in path.iterdir()} == set(files), "Output inventory differs; no files overwritten")
    for name, expected in files.items():
        item = path / name
        require(item.is_file() and not item.is_symlink() and item.read_bytes() == expected,
                f"Output differs: {name}; no files overwritten")


def generate(root, check=False):
    # Canonicalize the root first (Windows temp paths can use 8.3 aliases).
    root = root.resolve()
    source = (root / SOURCE).read_bytes()
    catalog = (root / CATALOG).read_bytes()
    files, manifest = derive(source, catalog)
    path = root / OUTPUT
    drafts = root / OUTPUT.parent
    require(drafts.resolve() == drafts and path.resolve().parent == drafts,
            "Output must remain inside the local drafts directory")
    if check or path.exists() or path.is_symlink():
        verify_output(path, files)
    else:
        require(path.parent.is_dir() and not path.parent.is_symlink(), "Missing or unsafe drafts directory")
        temporary = Path(tempfile.mkdtemp(prefix=".05B-", dir=path.parent))
        try:
            for name, data in files.items():
                (temporary / name).write_bytes(data)
            verify_output(temporary, files)
            temporary.rename(path)
        finally:
            if temporary.exists():
                shutil.rmtree(temporary)
        verify_output(path, files)
    require((root / SOURCE).read_bytes() == source, "Source changed during run")
    require((root / CATALOG).read_bytes() == catalog, "Catalog changed during run")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify output without writing")
    args = parser.parse_args()
    try:
        result = generate(ROOT, args.check)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"PASS: {result['chapter_count']} chapters, {result['place_count']} IDs, "
          f"byte-exact bodies, sources retained, output verified")
    print(json.dumps(result["links"], sort_keys=True))
    print(f"Output: {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
