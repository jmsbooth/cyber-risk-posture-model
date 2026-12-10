# CRPI release versioning policy

**Standard:** [Semantic Versioning 2.0.0](https://semver.org/)  
**Applies to:** the versioned CRPI repository distribution: reference implementation, its public API, canonical machine-readable contracts, paper source and PDF as release artifacts, proof/evidence tooling, and release documentation.  
**Version source of truth:** the `[project].version` field in `pyproject.toml`.  
**Tag convention:** Git tags use `vX.Y.Z` and, for deliberately approved prereleases, `vX.Y.Z-rc.N`. The leading `v` belongs to the tag, not the SemVer string.

## 1. Initial publication boundary

The **first approved public, stable CRPI publication/repository release is reserved for `1.0.0`**. The working pre-publication repository uses `1.0.0-rc.1` to identify its current release candidate, but this version is **neither a Git tag nor a GitHub Release nor an assertion that the manuscript is publication-ready**. The initial `1.0.0` release requires separate explicit author approval, completed scientific integrity and review gates, copyright/licensing and affiliation clearance, and a verified source-matched release artifact.

Pre-release candidates for that initial stable version proceed as `1.0.0-rc.1`, `1.0.0-rc.2`, `1.0.0-rc.3`, and so on. Do not advance to a stable `1.0.0` merely because a build succeeds. A prerelease Git tag or public Github Release must also be explicitly approved; this repository does **not** auto-create or auto-publish either.

**The manuscript and its PDF must never display or embed this repository SemVer in any title, author field, abstract, equation, figure, footer, citation, metadata, or other visible content.** Manuscript identity is the paper title, author, date, and archived source/PDF checksum. Its legacy editorial `v0.2` notation is not a SemVer release, and filenames such as `CRM_revised.pdf` or `config/*_v0.2.json` are historical artifact identifiers rather than current distribution versions. Version-tagged GitHub Releases provide the connection between repository SemVer and immutable paper binaries.

**Python packaging note:** When a wheel is built, Python's PEP 440 metadata normalization represents the SemVer prerelease `1.0.0-rc.1` as `1.0.0rc1` in the wheel filename and installed metadata. This is the same prerelease, not a second repository version or a release. The canonical Git version remains the literal value in `pyproject.toml`, and a Git tag (when authorized) uses its exact `v`-prefixed SemVer form.

## 2. Public compatibility contract

After 1.0.0, the following interfaces together constitute the published CRPI API:

- The documented Python exports in `models/__init__.py`, including call signatures, input units/ranges, output fields, and expected mathematical behavior.
- The canonical operational input fields (including the four `SOE_*` primitives) and JSON/CSV input, output, and profile schemas, CLI options, and documented error behavior.
- The mathematical meaning and reporting semantics of the five Tier 2 constructs, governing equations, initialization and state evolution, and interpretation of the CRPI outputs.
- The documented validity and data-qualification boundaries. Historical numerical fixtures, proof receipts, publication PDFs, and study preregistrations are **immutable evidence**, not silently replaceable API defaults.

The *schema/profile version* inside calibration JSON files is not the repository SemVer. A calibration profile can have its own governed scientific identity and unchanged numeric coefficients across successive software releases. Do not rename or rewrite historical profiles merely to match a repository release number.

## 3. What changes each digit

| Change type | Release impact after 1.0.0 | Examples |
| --- | --- | --- |
| Incompatible public contract or model semantics | **MAJOR**: `2.0.0` | Removing an exported Python function; changing required `SOE_*` fields without an adapter; changing a governing equation's semantics; incompatible interpretation of a previously reported score |
| Compatible new functionality | **MINOR**: `1.1.0` | Adding a new optional adapter or schema field, a separately documented compatible scoring pathway, or optional output diagnostics |
| Compatible bug, test, citation, or clarity correction | **PATCH**: `1.0.1`, `1.0.2`, ..., `1.0.125` | Fixing implementation defects while maintaining the declared interface; improving figures, references, or manuscript readability without changing model meaning |
| Unreleased change or candidate refinements | No stable release yet | Collect commits under `Unreleased`; increment `-rc.N` only when a new review candidate is deliberately cut |

The PATCH digit has **no artificially imposed ceiling**. A patch increment is a release decision, **not a requirement to tag every Git commit**. After a minor or major bump, subordinate digits return to zero per SemVer. A purported fix that materially changes numerical results, meaning or compatibility warrants a documented compatibility review; calling something a “bug fix” does not automatically make it a PATCH release.

## 4. Commit, PR and changelog discipline

Use descriptive commits, preferably `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `research:`, and `release:`. Mark incompatible API changes explicitly with `BREAKING CHANGE:` and a migration path. A commit prefix is **not a substitute** for judging compatibility.

Each PR should document the change category, public API/construct effect, calibration/profile/evidence implications, required tests, the intended next version, and whether an immutable research artifact is affected. Accumulate changes under **Unreleased** in `CHANGELOG.md`; at release, freeze a dated `[X.Y.Z]` entry with relevant PRs, exact release commit/tag, binary digest and remaining research limitations. Never retrospectively assign stable versions to historical commits that were not tagged and published.

## 5. Reproducible release procedure (human-controlled)

1. Review the current branch, all open scientific/technical findings, the 30-item bibliography/claim audit, formal correspondence, independent review, and permission to publish. For initial 1.0.0, use [initial publication gate](INITIAL_RELEASE_1.0.0_CHECKLIST.md).
2. Merge reviewed changes into the release branch, or create a dedicated final release-candidate branch. Change `[project].version` once to the chosen SemVer and update the changelog.
3. Run `python scripts/check_versioning.py` and the full Python/numerical/Lean/LaTeX/PDF suite at that exact source SHA. Record PDF SHA-256 and verification run IDs. Confirm the version string does **not** occur in LaTeX source, rendered pages or PDF metadata.
4. Obtain explicit author/publication/IP/affiliation approval; do not infer this from passing tests, a merged PR, or a repository being public. No field-data release is authorized by this procedure.
5. Create an **annotated**, immutable `vX.Y.Z` tag pointing to the approved release commit, then prepare a GitHub Release with source, PDF as attached version-neutral binary, checksums, method limitations, and approvals. Do not create or modify a tag/release before authorization.
6. For subsequent compatible updates, increment PATCH (potentially for many releases); for compatible capability additions, MINOR; for breaking changes, MAJOR. Do not reuse, force-update, or delete a published release/tag to fix a mistake.

Example **after approval**, not to execute now:

```bash
python scripts/check_versioning.py --tag v1.0.0 --stable
git tag -a v1.0.0 -m "CRPI initial approved foundation publication 1.0.0"
git push origin v1.0.0
```

The independent empirical pilot remains governed by Issue #9; publishing a foundation manuscript does not convert synthetic evidence into field validation.
