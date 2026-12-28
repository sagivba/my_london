#!/usr/bin/env python3
"""Build an unpublished image audit from cached Commons metadata and explicit review choices."""
import argparse
import collections
import hashlib
import html
import importlib.util
import json
import re
import subprocess
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("commons_audit", Path(__file__).with_name("Q2_VERIFY_LONDON_IMAGES.py"))
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)
ROOT, RESEARCH, CACHE = audit.ROOT, audit.RESEARCH, audit.CACHE
OUT = CACHE.parent
BASE_COMMIT = "6b5e06f1a12c52f9adbc84aa12971c092d1dd44f"
# Explicit review decisions: selected title, fit scope, Hebrew alt and caveats.
# Default selection is the first source report's actual candidate (ordered inventory).
CHOICES = {
    1: (None, "direct", "המגדל הלבן במצודת לונדון", ""),
    2: (None, "direct", "כיפת קתדרלת סנט פול במבט מ-One New Change", "מקור גדול מאוד; להקטין תוך ציון שינויים."),
    3: ("Running Cash Note - Bank of England Museum - Joy of Museums.jpg", "exhibit", "שטר Running Cash Note במוזיאון בנק אנגליה", "חזית הבנק היא מועמד משני, לא חזית מוזיאון מזוהה."),
    4: (None, "direct", "בית המשפט המלכותי לצדק, מבט רחב", "פרט פנים עדיין חסר; שתי התמונות הן של המבנה."),
    5: (None, "direct", "האולם הגדול בגילדהול", "דוח 01 תיאר חזית; קטגוריית Commons היא Great Hall, Guildhall."),
    6: (None, "direct", "דמויות מוארות באמפיתיאטרון הרומי מתחת לגילדהול", ""),
    7: (None, "direct_historical", "כניסה לשוק סמיתפילד בעת הסבתו למוזיאון לונדון", "תיעוד של ההסבה ב-2022, לא מצב הפתיחה הנוכחי ולא האתר הישן."),
    8: (None, "direct", "מוזיאון המיתראום בלונדון", ""),
    9: (None, "direct", "גשר המילניום וקתדרלת סנט פול מעבר לתמזה", ""),
    10: (None, "direct", "קהל בתיאטרון הגלוב בלונדון", ""),
    11: (None, "direct", "ארמון וסטמינסטר וגשר וסטמינסטר", ""),
    12: (None, "direct", "החזית המערבית של מנזר וסטמינסטר", "CC BY 1.0; התמונה קטנה ותיאור ספרדי שגוי מציין Cathedral; שם הקובץ והקטגוריה מזהים Abbey."),
    13: (None, "direct", "חדרי המלחמה של צ׳רצ׳יל", ""),
    14: (None, "direct_historical", "חזית הגלריה הלאומית לפורטרטים לפני 2023", "צולם ב-2015, לפני השיפוץ."),
    15: (None, "direct", "הגלריה הלאומית בכיכר טרפלגר", ""),
    16: ("Entrance to the Courtauld Gallery.jpg", "direct_historical", "כניסה לגלריית קורטולד", "תצלום 2009, טרם השיפוץ. תצלום פנים 2022 קיים כחלופה קטנה (640×491)."),
    17: (None, "direct", "אגף Strand של סומרסט האוס", ""),
    18: (None, "direct", "ארמון בקינגהאם", ""),
    19: (None, "direct", "כניסה למכון המלכותי בלונדון", "נבדל מתמונת מוצג מוזיאון פאראדיי."),
    20: (None, "exhibit", "מוצג מחלק המוזיאון במכון המלכותי", "התיאור מאמת את חלק המוזיאון; הכותרת מזהה condenser. אין להסיק שיוך היסטורי מעבר לכך."),
    21: (None, "direct", "החצר הגדולה במוזיאון הבריטי", "גרסה חתוכה."),
    22: (None, "direct", "מוזיאון סר ג׳ון סואן בלינקולנס אין פילדס", ""),
    23: (None, "direct", "הספרייה הבריטית", ""),
    24: (None, "direct", "חזית המוזיאון לארכאולוגיה מצרית על שם פטרי", ""),
    25: (None, "direct", "בניין Wellcome בלונדון", ""),
    26: (None, "direct", "כניסה ל-St Bride Institute ול-St Bride Foundation", "נבדקה תצוגה מקדימה: מעל הדלת כתוב St Bride Institute ולצידה שלט St Bride Foundation; אין בלבול עם הכנסייה."),
    28: (None, "context_only", "מבנה מרכז JW3 המארח את Two Rooms", "תצלום 2014 של JW3, לא חלל Two Rooms. חיפוש ממוקד ומקורות מוסדיים לא העלו תצלום חלל ברישיון מוכח; אין להציג כתמונה של התערוכה."),
    29: (None, "direct", "חזית מוזיאון ויקטוריה ואלברט בלונדון", "PD-self אומת בוויקיטקסט; יוצר David Castor."),
    30: (None, "direct", "מוזיאון המדע מרחוב Exhibition Road", "גרסה חתוכה."),
    31: (None, "direct", "האולם המרכזי של מוזיאון הטבע בלונדון", ""),
    32: (None, "direct", "Lowther Lodge, מטה החברה הגאוגרפית המלכותית", ""),
    33: (None, "direct", "רויאל אלברט הול", ""),
    34: (None, "direct", "מוזיאון העיצוב בקנסינגטון", "לא האתר הקודם."),
    35: (None, "direct", "ארמון קנסינגטון", ""),
    36: (None, "exhibit", "הפסל Needless Alarms מאת פרדריק לייטון בבית לייטון", "יצירת פיסול, לא ציור או חזית."),
    37: (None, "direct", "טייט מודרן ב-2023", ""),
    38: (None, "direct", "BFI Southbank", ""),
    39: (None, "exhibit", "מוצג Vegetable Lamb במוזיאון הגנים", "מוצג ולא חזית."),
    40: ("Lambeth Palace gatehouse 2025-06-27.jpg", "direct", "שער ארמון למבת׳", "נבדל ממבנה הספרייה החדש."),
    41: (None, "direct", "מוזיאון המלחמה האימפריאלי בלונדון", "גרסה נגזרת; Commons מייחס ל-K.ristof."),
    42: (None, "direct", "מוזיאון פרויד במבט מהגן", ""),
    43: (None, "direct", "בית קנווד", ""),
    44: (None, "direct", "החלק המזרחי של בית העלמין הייגייט", ""),
    45: (None, "direct", "כניסה לגלריית ויליאם מוריס בוולת׳מסטו", ""),
    46: (None, "direct", "החזית הצפונית של בית צ׳יזוויק", ""),
    47: (None, "direct", "מוזיאון הרציפים במחסן לשעבר ב-West India Quay", ""),
    48: (None, "direct", "Flamsteed House במצפה גריניץ׳", "לא ראיית פתיחה או נגישות נוכחית."),
    49: (None, "direct", "המוזיאון הימי הלאומי בגריניץ׳", "Commons: תבנית CC BY 2.0 ואימות Flickr ב-2010 (reviewed-pass-change); שדה Permission מציין 3.0. היוצר בתיאור הוא Herry Lawford, לא המעלה Sue Wallace. נבחר 2.0 לפי תבנית הרישוי וביקורת Flickr."),
    50: (None, "direct", "בית הדקלים בגני קיו", ""),
    51: (None, "direct", "בית המלכה בגריניץ׳", ""),
    52: ("Lambeth Palace Library 2021.jpg", "direct", "מבנה ספריית ארמון למבת׳, מבט מדרום", "תצלום 2021 ולא המבנה בעת ההקמה ב-2020; נבדל מהארמון."),
}
# The primary metadata files for exceptional cases were inspected directly.
REVISION_CACHE = "edde1867259592b7d44a.json"
COURTAULD_2022 = "Inside the Courtauld Institute art gallery - geograph.org.uk - 7326821.jpg"

def clean(value):
    value = re.sub(r"<style\b[^>]*>.*?</style>", "", str(value), flags=re.S|re.I)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", value)).split())

def val(ext, key):
    return clean(ext.get(key, {}).get("value", ""))

def candidate(title, refs, record, number, selected, fit, alt, note):
    page = record["page"]
    info = (page.get("imageinfo") or [{}])[0] if page else {}
    e = info.get("extmetadata", {})
    artist = val(e, "Artist")
    license_name, license_url = val(e,"LicenseShortName"), val(e,"LicenseUrl")
    evidence = [record["cache"]]
    if number == 29:
        artist, license_name = "David Castor (dcastor)", "Public domain (PD-self)"
        evidence.append(REVISION_CACHE)
    if number == 49:
        artist = "Herry Lawford (Wolfiewolf)"
        evidence.append(REVISION_CACHE)
    if number == 26:
        evidence.append("e91d1378e4a0a017cd0b.json")
    if license_name == "CC0" and "zero/1.0" in license_url:
        license_name = "CC0 1.0"
    if title.startswith("Degas - "):
        license_name = "Public domain (PD-old-70-expired; CC-PD-Mark)"
    attribution = val(e, "Attribution") or artist
    if artist == "Diliff":
        attribution = "Photo by DAVID ILIFF"
    if title.startswith("Degas - "):
        attribution = "Edgar Degas; photo credit: The Samuel Courtauld Trust, The Courtauld Gallery, London"
    page_url = info.get("descriptionurl")
    credit = f"{attribution} / Wikimedia Commons / {title} / {license_name}"
    if license_url:
        credit += f" ({license_url})"
    if page_url:
        credit += f" / {page_url}"
    if "cropped" in title.lower():
        credit += " / existing cropped version"
    if selected:
        candidate_fit, candidate_alt, candidate_note = fit, alt, note
    else:
        candidate_fit, candidate_alt, candidate_note = "direct_or_detail", val(e,"ObjectName") or title, "חלופה; התאמה לפי כותרת, תיאור וקטגוריות."
        if number == 3:
            candidate_fit, candidate_note = "context_only", "חזית הבנק, לא כניסה מזוהה למוזיאון."
        if number == 4:
            candidate_note = "מבט נוסף על המבנה, לא פרט פנים."
        if number == 16:
            candidate_fit = "direct_historical" if "Coultauld" in title or "Courtauld galleries" in title else "detail_or_exhibit"
            candidate_note = "פרט/יצירה/פנים המשויכים לגלריה; לא תמונת חזית עדכנית."
            if title == COURTAULD_2022:
                candidate_fit, candidate_note = "direct", "צילום פנים מ-2022; 640×491 בלבד."
            if title.startswith("Degas - "):
                candidate_fit, candidate_note = "exhibit", "יצירה באוסף; לא מבנה. לא נבחרה; נדרשת בדיקת תנאי שימוש בתצלום."
        if number == 28:
            candidate_fit, candidate_note = "context_only", "מבנה JW3 בלבד, לא התערוכה."
        if number == 52:
            candidate_note = "התמונה מתעדת את המבנה ב-2020, בעת השלמתו."
    checked_at = json.loads((CACHE / record["cache"]).read_text(encoding="utf-8"))["retrieved_utc"]
    rights_known = bool(artist and license_name and (license_url or license_name.startswith("Public domain")) and not val(e,"Restrictions"))
    return {
        "title": title, "canonical_title": page.get("title") if page else None,
        "source": "Wikimedia Commons", "report_refs": refs, "cache_refs": evidence,
        "page_id": page.get("pageid") if page else None, "checked_at": checked_at,
        "creator": artist or None, "creator_metadata": val(e, "Artist")[:250] or None,
        "license": license_name or None, "license_url": license_url or None,
        "license_template": val(e,"License") or ("PD-self" if number == 29 else None),
        "rights_status": "metadata_supported" if rights_known else "needs_review",
        "credit": credit if rights_known else None, "original_credit": val(e,"Credit")[:300] or None,
        "source_url": page_url, "file_url": info.get("url"), "width": info.get("width"),
        "height": info.get("height"), "bytes": info.get("size"), "sha1": info.get("sha1"), "mime": info.get("mime"),
        "photo_date": val(e,"DateTimeOriginal") or None, "file_timestamp": info.get("timestamp"),
        "description_evidence": val(e,"ImageDescription")[:250] or None,
        "categories_evidence": val(e,"Categories") or None,
        "restrictions": val(e,"Restrictions") or None,
        "fit": candidate_fit, "alt": candidate_alt, "fit_note": candidate_note,
        "selected": selected, "visual_check": "thumbnail_confirmed" if number == 26 else "not_performed",
    }

def build():
    # Reproduce the historical audit, not the current publication catalog.
    catalog_bytes = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASE_COMMIT}:content-planning/04_CATALOG.json"])
    places, _ = audit.inventory(json.loads(catalog_bytes))
    inventory = json.loads((OUT/"inventory.json").read_text(encoding="utf-8"))
    raw = json.loads((OUT/"metadata.json").read_text(encoding="utf-8"))
    assert set(inventory) == set(places)
    rows = []
    for pid, names in sorted(inventory.items()):
        number = int(pid.split("-")[1])
        choice, fit, alt, note = CHOICES[number]
        selected = choice or next(iter(names))
        assert selected in names, (pid, selected)
        images = [candidate(t, refs, raw[t], number, t==selected, fit, alt, note) for t, refs in names.items()]
        pick = next(i for i in images if i["selected"])
        missing = [k for k in ("creator","license","credit","source_url","file_url","width","height","sha1") if not pick[k]]
        status = "metadata_verified" if not missing and pick["rights_status"] == "metadata_supported" else "blocked"
        if fit in {"context_only", "category_only"} and status != "blocked":
            status = "needs_review"
        rows.append({"place_id":pid, "name":places[pid]["name"],"name_he":places[pid]["name_he"],
                     "baseline": "gap_12" if number in audit.GAPS else "candidate_39",
                     "status":status,"selected_title":selected,"missing_fields":missing,"notes":note,
                     "images":images})
    reports = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(RESEARCH.glob("Q2-IMAGES-LONDON*.md"))}
    counts = collections.Counter(r["status"] for r in rows)
    gaps = collections.Counter(r["status"] for r in rows if r["baseline"]=="gap_12")
    images = [i for r in rows for i in r["images"]]
    shas = collections.Counter(i["sha1"] for i in images if i["sha1"])
    duplicate = sorted(s for s,n in shas.items() if n>1)
    assert len(rows)==51 and len(set(r["place_id"] for r in rows))==51
    assert not duplicate, duplicate
    assert all(sum(i["selected"] for i in r["images"]) == 1 for r in rows)
    return {"schema_version":1,"base_commit":BASE_COMMIT,
            "scope":"LONDON","q2_approval":False,"publication":False,
            "method":"Commons action=query imageinfo/extmetadata; metadata identity check plus one temporary visual preview for PLACE-0026; no image assets retained or published",
            "catalog_sha256":hashlib.sha256(catalog_bytes).hexdigest(),
            "source_report_sha256":reports,"targeted_gap_evidence":{"PLACE-0026":{"thumbnail_cache":"e91d1378e4a0a017cd0b.json","thumbnail_sha256":"9939d9ba861b6cf82213ed38e48903c3b9de799a88bdc8bed03646d39dd0fda8","observed_signs":["St Bride Institute","St Bride Foundation"]},"PLACE-0028":{"official_sources":["https://jewishmuseum.org.uk/whats-on/two-rooms/","https://www.jw3.org.uk/visit-two-rooms-by-jewish-museum-london-at-jw3-dt79","https://jewishmuseum.org.uk/collections/image-licensing/"],"result":"No verified reuse license for a photograph of the exhibition space; institutional collection-image policy requires licensing. Context photo only."}},"summary":{"places":len(rows),"candidates":len(images),"status":dict(counts),
            "gap_12_status":dict(gaps), "duplicate_sha1":duplicate},"places":rows}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    manifest=build()
    path=OUT/"Q2_IMAGE_MANIFEST.json"
    if args.check:
        assert json.loads(path.read_text(encoding="utf-8"))==manifest, "manifest differs"
    else:
        audit.write_json(path, manifest)
    print(json.dumps(manifest["summary"],ensure_ascii=False))
if __name__=="__main__":
    main()
