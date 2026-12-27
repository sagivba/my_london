"""Offline regression tests for the frozen London image audit."""
import hashlib
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "content-planning/research/Q2-IMAGE-METADATA"
SPEC = importlib.util.spec_from_file_location("image_manifest", ROOT/"scripts/Q2_BUILD_LONDON_IMAGE_MANIFEST.py")
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class ImageAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((DIR/"Q2_IMAGE_MANIFEST.json").read_text())
        cls.rows = {row["place_id"]: row for row in cls.manifest["places"]}

    def test_frozen_inventory(self):
        ids = {f"PLACE-{n:04d}" for n in range(1,53)}-{"PLACE-0027"}
        self.assertEqual(set(self.rows),ids)
        self.assertEqual(len(self.manifest["places"]),51)
        self.assertEqual(sum(r["baseline"]=="gap_12" for r in self.rows.values()),12)
        self.assertEqual({pid for pid,r in self.rows.items() if r["status"]!="metadata_verified"},
                         {"PLACE-0028"})
        self.assertFalse(self.manifest["q2_approval"])
        self.assertFalse(self.manifest["publication"])

    def test_deterministic_manifest_and_source_integrity(self):
        self.assertEqual(module.build(),self.manifest)
        self.assertEqual(len(self.manifest["source_report_sha256"]),7)
        for name, digest in self.manifest["source_report_sha256"].items():
            self.assertEqual(hashlib.sha256((DIR.parent/name).read_bytes()).hexdigest(),digest)

    def test_metadata_links_and_duplicates(self):
        images = [im for row in self.rows.values() for im in row["images"]]
        self.assertEqual(len(images),75)
        for im in images:
            for key in ("creator","license","credit","source_url","file_url","sha1","alt","fit"):
                self.assertTrue(im[key],(im["title"],key))
            self.assertTrue(im["license_url"] or im["license"].startswith("Public domain"))
            self.assertGreater(im["width"],0)
            self.assertGreater(im["height"],0)
            self.assertTrue(im["source_url"].startswith("https://commons.wikimedia.org/"))
            self.assertTrue(im["file_url"].startswith("https://upload.wikimedia.org/"))
            self.assertEqual(im["visual_check"],"thumbnail_confirmed" if im["title"]=="At London 2026 0102.jpg" else "not_performed")
            for ref in im["cache_refs"]:
                self.assertTrue((DIR/"cache"/ref).is_file())
        self.assertEqual(len({im["sha1"] for im in images}),len(images))
        self.assertEqual(len({im["page_id"] for im in images}),len(images))
        for r in self.rows.values():
            self.assertEqual(sum(im["selected"] for im in r["images"]),1)

    def test_specific_distinctions(self):
        def chosen(pid):
            return next(i for i in self.rows[pid]["images"] if i["selected"])
        self.assertNotEqual(chosen("PLACE-0019")["sha1"],chosen("PLACE-0020")["sha1"])
        self.assertNotEqual(chosen("PLACE-0040")["sha1"],chosen("PLACE-0052")["sha1"])
        self.assertEqual(chosen("PLACE-0028")["fit"],"context_only")
        self.assertEqual(chosen("PLACE-0029")["license"],"Public domain (PD-self)")
        self.assertEqual(chosen("PLACE-0049")["creator"],"Herry Lawford (Wolfiewolf)")
        self.assertEqual(chosen("PLACE-0012")["license"],"CC BY 1.0")

    def test_not_in_content_allowlist(self):
        roots = (ROOT/"scripts/content-paths.txt").read_text().splitlines()
        self.assertNotIn("content-planning",roots)
        self.assertFalse(any(p.suffix.lower() in {".jpg",".jpeg",".png",".webp"} for p in DIR.rglob("*")))

if __name__=="__main__":
    unittest.main()
