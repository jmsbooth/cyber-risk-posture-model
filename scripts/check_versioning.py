"""Validate CRPI SemVer and protect the version-neutral paper. No publication actions."""
from __future__ import annotations
import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUM = r"(?:0|[1-9][0-9]*)"
IDENT = r"(?:0|[1-9][0-9]*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)"
BUILD = r"(?:[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)"
SEMVER_RE = re.compile(
    rf"^(?P<major>{NUM})\.(?P<minor>{NUM})\.(?P<patch>{NUM})"
    rf"(?:-(?P<prerelease>{IDENT}(?:\.{IDENT})*))?"
    rf"(?:\+(?P<build>{BUILD}))?$"
)
DOCUMENT_VERSION_RE = re.compile(
    rf"(?<![A-Za-z0-9/])v?{NUM}\.{NUM}\.{NUM}"
    rf"(?:-{IDENT}(?:\.{IDENT})*)?(?:\+{BUILD})?"
)

# Rendered PDFs contain heading numbers such as 5.1.1 and plot tick sequences
# such as 0.60.4. Only treat explicitly labeled releases as SemVer in extracted
# PDF text. The LaTeX SOURCE remains subject to the broader strict check above.
PDF_MARKED_VERSION_RE = re.compile(
    rf"(?:\b(?:version|release|semver)[ \t]*[:=]?[ \t]*v?|(?<![A-Za-z0-9])v)"
    rf"{NUM}\.{NUM}\.{NUM}(?:-{IDENT}(?:\.{IDENT})*)?(?:\+{BUILD})?",
    flags=re.IGNORECASE,
)


def validate_semver(value: str) -> re.Match[str]:
    match = SEMVER_RE.fullmatch(value)
    if not match:
        raise ValueError(f"Invalid Semantic Versioning 2.0.0 value: {value!r}")
    return match


def read_version(root: Path = ROOT) -> str:
    content = (root / "pyproject.toml").read_text(encoding="utf-8")
    section = re.search(r"(?ms)^\[project\]\s*\n(?P<body>.*?)(?=^\[|\Z)", content)
    if section is None:
        raise ValueError("Missing [project] metadata in pyproject.toml")
    entries = re.findall(r"(?m)^version\s*=\s*([\"'])([^\"']+)\1\s*$", section.group("body"))
    if len(entries) != 1:
        raise ValueError("[project] must declare exactly one literal version")
    version = entries[0][1]
    validate_semver(version)
    return version


def check_release(*, root: Path = ROOT, tag: str | None = None,
                  stable: bool = False, check_pdf: bool = False) -> str:
    version = read_version(root)
    parsed = validate_semver(version)
    if int(parsed.group("major")) < 1:
        raise ValueError("The initial stable CRPI version is reserved for 1.0.0")
    if stable and (parsed.group("prerelease") or parsed.group("build")):
        raise ValueError("Stable release must not contain prerelease/build labels")
    if tag is not None and tag != f"v{version}":
        raise ValueError(f"Tag/version mismatch: {tag!r}; expected v{version}")

    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    if version not in changelog:
        raise ValueError(f"Version {version!r} missing from CHANGELOG.md")
    if parsed.group("prerelease") and "## Unreleased" not in changelog:
        raise ValueError("Pre-release requires an Unreleased changelog")
    if not parsed.group("prerelease") and f"## [{version}]" not in changelog:
        raise ValueError("Stable release requires a dated versioned changelog section")

    manuscript = (root / "paper/CRM_revised.tex").read_text(encoding="utf-8")
    if DOCUMENT_VERSION_RE.search(manuscript) or version in manuscript:
        raise ValueError("Repository SemVer is forbidden inside the manuscript")

    if check_pdf:
        try:
            import fitz
        except ImportError as exc:
            raise RuntimeError("--check-pdf requires pymupdf") from exc
        file = root / "paper/build/CRM_revised.pdf"
        binary = file.read_bytes()
        with fitz.open(file) as doc:
            rendered = "\n".join(page.get_text(sort=True) for page in doc)
            info = doc.metadata or {}
            metadata = "\n".join(str(info.get(k) or "") for k in
                                 ("title", "author", "subject", "keywords"))
            if PDF_MARKED_VERSION_RE.search(rendered + "\n" + metadata):
                raise ValueError("Repository-style SemVer found in PDF text or metadata")
            if version in rendered or version in metadata:
                raise ValueError("Current repository version found in PDF")
            print(f"SemVer-neutral PDF PASS: {len(doc)} pages; "
                  f"SHA-256 {hashlib.sha256(binary).hexdigest()}")
    print(f"CRPI SemVer PASS: {version} (tag name would be v{version})")
    return version


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="Require exact v-prefixed Git tag match")
    parser.add_argument("--stable", action="store_true", help="Reject prereleases")
    parser.add_argument("--check-pdf", action="store_true",
                        help="Inspect PDF text and descriptive metadata with PyMuPDF")
    args = parser.parse_args()
    check_release(tag=args.tag, stable=args.stable, check_pdf=args.check_pdf)


if __name__ == "__main__":
    main()
