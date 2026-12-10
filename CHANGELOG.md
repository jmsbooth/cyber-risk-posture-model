# Changelog

The CRPI repository follows [Semantic Versioning 2.0.0](https://semver.org/) with rules in [docs/VERSIONING.md](docs/VERSIONING.md). **No versioned Git tag or GitHub Release has been created.** This record distinguishes historical development milestones from actual releases.

## Unreleased — initial 1.0.0 release candidate

### Pending release governance
- Reserve **1.0.0** for the author's first approved stable public publication and repository release. The current distribution metadata denotes **1.0.0-rc.1** only; it is not a published release.
- Add an explicit public compatibility contract, version validation, release gates and a manifest of historical work.
- Retain the manuscript and PDF free of repository SemVer labels; stable identity will be expressed through the release tag plus immutable source/PDF hashes.

### Research and manuscript changes awaiting PR review
- [PR #14](https://github.com/jmsbooth/cyber-risk-posture-model/pull/14): reader-first mathematical paper, governing model after construct and temporal definitions, expanded normalization/stock-flow explanations, empirical and calibration boundaries, improved graphics and tables, and **USOM → Security Operations Effectiveness (SOE)** across active code/Lean/measurement inputs.
- [PR #14](https://github.com/jmsbooth/cyber-risk-posture-model/pull/14): source-matched 49-page PDF, 52 Python tests, Lean theorem audits and CI; prior v0.1 synthetic records retained for reproducibility and compatibility.
- [PR #13](https://github.com/jmsbooth/cyber-risk-posture-model/pull/13): separate referee packet and publication-readiness assessment remain open. No independent journal acceptance, initial stable release or organizational field validation is claimed.

## Historical milestones — unversioned research development (not releases)

| Date | Commit or PR | Scope |
| --- | --- | --- |
| 2026-08-31 | Initial commit \`69b53092f58d\` | Research repository initialized |
| 2026-09-01–02 | \`ae2fabd0f3fb\`, \`6752d3a32162\` | Initial paper and scope-aware calculation walkthrough |
| 2026-10-22 | PRs #1, #2, #3 | Lean proof phases A/B/C: boundedness, aggregation, direction, and persistence |
| 2026-10-22 | PR #4 | Phase D reference/Decimal conformance and scoped proof acceptance |
| 2026-10-23 | PRs #6, #7 | Source-matched 39/41-page PDFs, operational inputs and synthetic stress evidence |
| 2026-10-24 | PRs #8, #10 | Provisional 15-input measurement pilot, preregistration tooling, guarded private intake |
| 2026-10-25 | PR #11, merge \`0ed3d9e\` | Prospective partner qualification and field-measurement preparation merged into \`main\` |
| 2026-10-28–12-09 | Draft PR #14 | Unmerged SOE rename, manuscript redesign, 49-page PDF and formal/numerical tests |

Historical commit dates describe when development happened. These entries intentionally **do not** invent \`0.x\` or \`1.x\` releases that never existed.

<!-- Upon approved publication, move the applicable Unreleased items into a dated ## [1.0.0] entry and record the immutable tag, commit, PDF SHA-256 and approvals. -->
