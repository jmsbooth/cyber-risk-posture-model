"""CRPI SemVer policy regression tests."""
from __future__ import annotations
import tempfile
import unittest
from pathlib import Path
from scripts.check_versioning import (
    DOCUMENT_VERSION_RE, PDF_MARKED_VERSION_RE, check_release, read_version, validate_semver
)

class SemVerTests(unittest.TestCase):
    def test_canonical_candidate(self):
        self.assertEqual(check_release(), read_version())
        self.assertGreaterEqual(int(validate_semver(read_version()).group("major")), 1)

    def test_long_patch_and_legal_prerelease(self):
        self.assertEqual(validate_semver("1.0.12345678901234567890").group("patch"),
                         "12345678901234567890")
        for v in ("1.0.0-rc.1", "1.2.3", "2.10.0-alpha.4+sha.abcd", "1.0.0+build.001"):
            with self.subTest(v=v):
                self.assertIsNotNone(validate_semver(v))

    def test_invalid_semver(self):
        for v in ("v1.0.0", "1.0", "01.0.0", "1.02.0", "1.0.04", "1.0.0-",
                  "1.0.0-rc.01", "1.0.0+", "1.0.0-rc..2", "1.0.0+build..2"):
            with self.subTest(v=v):
                with self.assertRaises(ValueError):
                    validate_semver(v)

    def test_tag_exactness(self):
        v = read_version()
        self.assertEqual(v, check_release(tag="v"+v))
        for wrong in (v, "v9.9.9"):
            with self.assertRaisesRegex(ValueError, "Tag/version mismatch"):
                check_release(tag=wrong)

    def test_manuscript_has_no_semver(self):
        src = (Path(__file__).resolve().parents[1]/"paper/CRM_revised.tex").read_text()
        self.assertIsNone(DOCUMENT_VERSION_RE.search(src))
        self.assertNotIn(read_version(), src)
        self.assertIsNotNone(DOCUMENT_VERSION_RE.search("v1.0.0"))
        self.assertIsNone(DOCUMENT_VERSION_RE.search("draft v0.2"))

    def test_pdf_heading_numbers_are_not_versions(self):
        for text in ("5.1.1  Purpose", "8.6.1 Calibration", "0.60.4 Graph tick labels"):
            with self.subTest(text=text):
                self.assertIsNone(PDF_MARKED_VERSION_RE.search(text))
        self.assertIsNotNone(PDF_MARKED_VERSION_RE.search("Release 1.0.0"))
        self.assertIsNotNone(PDF_MARKED_VERSION_RE.search("version: 1.0.1234"))
        self.assertIsNotNone(PDF_MARKED_VERSION_RE.search("v1.0.0-rc.2"))

    def test_metadata_is_source(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            path=root/"pyproject.toml"
            path.write_text("[project]\nname='crpi'\nversion = '1.0.9999'\n"
                            "[tool.example]\na=1\n", encoding="utf-8")
            self.assertEqual(read_version(root), "1.0.9999")
            path.write_text("[project]\nversion = '01.0.0'\n",encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"Invalid Semantic"):
                read_version(root)

if __name__ == "__main__":
    unittest.main()
