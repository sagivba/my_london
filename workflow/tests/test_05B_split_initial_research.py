"""Regression tests for the London P0 corpus splitter."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "split_initial_research", ROOT / "scripts/05B_SPLIT_INITIAL_RESEARCH.py"
)
split = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(split)


class SplitInitialResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / split.SOURCE).read_bytes()
        cls.catalog = (ROOT / split.CATALOG).read_bytes()

    def test_full_corpus_byte_exact_and_shared_mapping(self):
        files, manifest = split.derive(self.source, self.catalog)
        self.assertEqual(len(files), 51)
        ids = manifest["by_place_id"]
        self.assertEqual(set(ids), split.EXPECTED_IDS)
        self.assertEqual(ids["PLACE-0019"]["file"], ids["PLACE-0020"]["file"])
        self.assertTrue(ids["PLACE-0020"]["shared_body"])
        # Chapter 39 is PLACE-0052, not PLACE-0039.
        chapter = next(c for c in manifest["chapters"] if c["heading"].startswith("### 39."))
        self.assertEqual(chapter["place_ids"], ["PLACE-0052"])
        for chapter in manifest["chapters"]:
            start, end = chapter["source_byte_range"]
            self.assertEqual(files[chapter["file"]][chapter["body_offset"]:], self.source[start:end])
        self.assertEqual(manifest["links"]["reference_definitions"], 275)
        self.assertEqual(manifest["links"]["wikilinks"], 1)

    def test_duplicate_metadata_id_rejected(self):
        source = self.source.replace(b"`PLACE-0002` \xc2\xb7 St Paul's Cathedral",
                                     b"`PLACE-0001` \xc2\xb7 St Paul's Cathedral", 1)
        self.assertNotEqual(source, self.source)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            split.derive(source, self.catalog)

    def test_missing_catalog_id_rejected(self):
        data = json.loads(self.catalog)
        data["entries"] = [entry for entry in data["entries"] if entry["id"] != "PLACE-0052"]
        with self.assertRaisesRegex(ValueError, "Unexpected catalog IDs"):
            split.derive(self.source, json.dumps(data).encode())

    def test_missing_reference_definition_rejected(self):
        source = self.source.replace(b"[ld1-1]: https://", b"[wrong-label]: https://", 1)
        with self.assertRaisesRegex(ValueError, "Unresolved references"):
            split.derive(source, self.catalog)

    def test_duplicate_reference_definition_rejected(self):
        source = self.source.replace(b"[ld1-2]: https://", b"[ld1-1]: https://", 1)
        with self.assertRaisesRegex(ValueError, "Duplicate reference"):
            split.derive(source, self.catalog)

    def test_repeated_run_is_identical_and_preserves_edits(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / split.OUTPUT).parent.mkdir(parents=True)
            (root / split.SOURCE).write_bytes(self.source)
            (root / split.CATALOG).write_bytes(self.catalog)
            first = split.generate(root)
            target = root / split.OUTPUT
            before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in target.iterdir()}
            self.assertEqual(split.generate(root), first)
            self.assertEqual(split.generate(root, check=True), first)
            # On Windows, a temporary root can also have a short-name alias.
            alias = root / "content-planning" / ".."
            self.assertEqual(split.generate(alias, check=True), first)
            self.assertEqual(before, {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in target.iterdir()})
            self.assertEqual((root / split.SOURCE).read_bytes(), self.source)
            self.assertEqual((root / split.CATALOG).read_bytes(), self.catalog)
            edited = target / first["by_place_id"]["PLACE-0001"]["file"]
            edited.write_bytes(b"edited draft")
            with self.assertRaisesRegex(ValueError, "Output differs"):
                split.generate(root)
            self.assertEqual(edited.read_bytes(), b"edited draft")


if __name__ == "__main__":
    unittest.main()
