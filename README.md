# Cyber Risk Posture Model

Reproducible research artifact for **A Dynamic, Decomposable Operational Cyber Risk
Posture Index**. The repository pairs the manuscript with a small executable reference
implementation, a versioned calibration profile, synthetic use cases, and mathematical
validation checks.

> **Research status:** mathematically specified and synthetically behavior-checked; not yet
> empirically validated. CRPI is an operational posture index, not a breach probability,
> financial-loss estimate, or security guarantee.

## Repository release versioning

The distribution's canonical [SemVer](https://semver.org/) is read from `pyproject.toml`. The current unpublished milestone is **1.0.0-rc.1**; the first approved stable publication/repository release is reserved for **1.0.0**. [Versioning and public API policy](docs/VERSIONING.md), [change history](CHANGELOG.md), and [initial release gates](docs/INITIAL_RELEASE_1.0.0_CHECKLIST.md) document how the work advances. The paper/PDF remains **SemVer-neutral**; version identity belongs in repository tags, release notes and source/PDF hashes, not in the manuscript. Scientific calibration profile identifiers and historical evidence version labels are independent of distribution SemVer.

## Publication revision in progress

The v0.2 manuscript uses the canonical **Security Operations Effectiveness (SOE)** construct and is a pre-submission review draft, **not** an author-approved journal or preprint submission. The current branch PDF is rebuilt from its LaTeX source and checked for page renderability, canonical SOE/RRAS names, and embedded title/author metadata. The earlier 41-page edition is retained at the immutable `main` commit [`0ed3d9e`](https://github.com/jmsbooth/cyber-risk-posture-model/tree/0ed3d9ef9ab52627068abeccebf100b58dc4e308); it must not be confused with the SOE revision. The filenames `CRM_revised.tex` and `CRM_revised.pdf` are legacy repository paths retained for compatibility; **CRPI** is the research model's name, not CRM. Historical v0.1 calibration and verification fixtures retain historical field names deliberately. See [SOE migration notes](docs/SOE_MIGRATION_V02.md) and [v0.2 review QA](verification/PUBLICATION_V02_REVIEW_QA.md).

## Start here

- [Read the manuscript source](paper/CRM_revised.tex)
- [Download the revised CRPI manuscript (PDF, 49-page v0.2 review draft)](paper/build/CRM_revised.pdf) — SOE migration, manuscript reorganization, expanded equation explanation, measurement validity boundary, calibration protocol, and revised figures. [v0.2 build and QA receipt](verification/PUBLICATION_V02_REVIEW_QA.md); [historical 41-page PDF receipt](verification/PUBLICATION_PDF_QA_PR7.md).
- [Run the reference model](models/crm_reference.py)
- [Inspect the calibration profile](config/calibration_soe_v0.2.json)
- [Review the synthetic scenarios](data/examples/scenarios_soe.csv)
- [Minimum operational inputs and calculation lineage](docs/CRPI_OPERATIONAL_INPUT_CONTRACT.md), with a [15-field provisional input dictionary](config/operational_input_contract_soe_v0.2.json)
- [Executed CRPI pressure-test findings](verification/STRESS_TEST_REPORT.md), [fixed output data](verification/stress_test_results.json), and [reproduction script](scripts/run_stress_tests.py)
- [Provisional raw-evidence measurement pilot](docs/OPERATIONAL_MEASUREMENT_PILOT.md), [15-input pilot profile](config/measurement_pilot_soe_v0.2.json), [fictional fixture](data/examples/operational_pilot_case_soe.json), and [synthetic baseline comparison](verification/MEASUREMENT_PILOT_REPORT.md)
- [Prospective external validation protocol](docs/EMPIRICAL_VALIDATION_STUDY_PROTOCOL.md) — study design only; no real organization data or outcome labels have been collected
- [Operational pilot Windows verification and semantic limits](verification/MEASUREMENT_PILOT_WINDOWS_ACCEPTANCE.md) — 37/37 tests, with external measurement validity still open
- [Prospective organizational study readiness pack](docs/PROSPECTIVE_PILOT_STARTER_PACK.md), [metadata-only registration example](config/prospective_pilot_registration.example.json), and [preflight validator](scripts/check_pilot_readiness.py) — all participant and data-use approvals remain **unobtained**
- [Prospective pilot participant brief](docs/PILOT_PARTICIPATION_BRIEF.md), [non-sensitive partner screening](docs/PILOT_PARTNER_FEASIBILITY_SCREENING.md), [independent 15-input source audit](docs/PILOT_15_INPUT_FIELD_AUDIT.md), [outcome feasibility decision](docs/PILOT_OUTCOME_FEASIBILITY_DECISION.md), and [private-data authorization requirements](docs/PILOT_PRIVATE_WORKSPACE_AND_AUTHORIZATION.md) — **no organization enrolled or records collected**

## Why this repository exists

Cyber risk changes over time and rarely has one explanatory driver. The paper defines a
bounded, decomposable model that keeps five operational constructs distinct:

| Construct | Meaning | Model role |
| --- | --- | --- |
| CM | Continuous Monitoring | Modulates how effectively operations can act on telemetry |
| CS | Consequence Severity | Represents consequence severity across governed domains |
| TE | Threat Exposure | Represents adversary pressure and exposure conditions |
| SOE | Security Operations Effectiveness | Represents operational execution and mitigation capability |
| RRAS | Resilience and Risk Assurance Score | Scalar structural-resilience summary |

The governing path is:

```text
TE + CS + R_j -> D_eff -> H -> R_inst
CM + SOE     -> M -------------^
R_inst + M    -> persistent stock S -> CRPI = max(R_inst, S)
```

The implementation mirrors the paper’s equations:

- resilience-adjusted consequence: `D_eff = sum(v_j D_j [1 - rho_j R_j])`, where each
  `R_j` is a domain-applicable resilience projection and scalar `RRAS` remains a
  reporting aggregate
- hazard pressure: `H = TE * D_eff`
- observability-modulated mitigation: `M = SOE * [m0 + (1 - m0) CM]`
- instantaneous residual posture: `R_inst = H * (1 - M)`
- persistent exposure: bounded exact stock-flow update with `beta`, `kappa`, and `dt`
- posture envelope: `CRPI = max(R_inst, S)`

Coverage is reported separately from posture. In addition to the Tier-2 aggregate and
minimum coverage diagnostics, the governing-path gate is
`C_gov = min(C_TE, C_CM, min_j C_Dj, min_j C_Rj, C_SOE)`. It is an evidence-completeness
qualification, not statistical confidence, and it never scales CRPI.

CRPI is scope-aware rather than executive-only. The same equations can be evaluated for
a component, sub-system, system, network, organizational domain, or enterprise. Parent
scores should use parent-scope evidence where available; a child-score average is a
separate roll-up and should be labelled as such.

The regularized geometric operator is zero-safe: one weak component contributes a
multiplicative penalty proportional to its governed weight without turning a non-zero
construct into an accidental absorbing zero.

## Formal verification and numerical conformance — Phases A–D

The [CRPI Formal Verification Protocol](docs/FORMAL_VERIFICATION_PROTOCOL.md) governs the mathematical scope, trusted axioms, version pins, source-to-manuscript correspondence, and release criteria.

**Phase A — Verified:** 11 Lean 4.24.0 theorem statements for elementary score algebra, consequence/hazard/mitigation/residual boundedness and the conditional posture envelope. [Archived evidence](verification/evidence/b50dea4aaf40cad56c42cff436d450278459efbf/summary.json) · [Proof ledger](formal/lean/PROOF_STATUS.md).

**Phase B — Verified (2026-10-22):** 24 additional Lean 4.24.0 statements for regularized geometric aggregation, zero-weight handling, endpoints, nonabsorbing zeros, and directional properties of the **composed instantaneous residual**. [Archived exact-revision evidence](verification/evidence/e457153dc5ac5b48b432b3a6fec57d492432b1bb/phase-b-summary.json) · [Claim-level status](formal/lean/PHASE_B_STATUS.md) · [Statement review](formal/lean/PHASE_B_STATEMENT_REVIEW.md).

**Phase C — Verified (2026-10-22):** 21 additional Lean 4.24.0 statements for bounded stock transitions, zero-rate identity, equilibrium, convergence and exact fixed-input cadence consistency. [Archived evidence](verification/evidence/9dab18ba0e7045c28754746a0ba61a2cb1d2e592/phase-c-summary.json) · [Claim-level status](formal/lean/PHASE_C_STATUS.md) · [Statement review](formal/lean/PHASE_C_STATEMENT_REVIEW.md).

**Phase D — Numerical conformance accepted (2026-10-22):** [Exact-revision evidence](verification/evidence/509c5ae448cddbcd062ad8c984c713d73c07c345/phase-d-summary.json) records 19/19 Python tests, 44 high-precision Decimal oracle fields, five invariants, 25 scenario rows and 56/56 repeated theorem axiom audits under pinned Lean 4.24.0. The [conformance ledger](verification/PHASE_D_STATUS.md) and [P1–P6 proof-coverage matrix](verification/PROOF_COVERAGE_MATRIX.md) distinguish supported mathematical claims from the paper's unformalized optional P6 derivative statement and broader empirical questions.

**Release boundary:** The required mathematical subclaims of Propositions 1–6 are machine-checked under documented hypotheses, and the Python implementation passed independently sourced numerical vectors. This is **not** a claim of empirically calibrated risk, breach probability, financial-loss prediction or universal floating-point correctness. Phase D's evidence collector did **not** run its optional PDF check. Separately, the new [41-page CRPI manuscript](paper/build/CRM_revised.pdf) has passed Tectonic 0.17.0 compilation, source-and-hash reconciliation, and [full-page visual publication QA](verification/PUBLICATION_PDF_QA_PR7.md). The previously published 39-page edition has its own [historical QA record](verification/PUBLICATION_PDF_QA.md). These publication qualifications are independent of mathematical proof and numerical conformance.

To reproduce the machine-checked mathematical proofs (with Lean 4.24.0 and pinned Mathlib):

```bash
cd formal/lean
lake build
lake env lean CRPI/Audit.lean
lake env lean CRPI/AuditB.lean
lake env lean CRPI/AuditC.lean
```

To rerun the complete numerical and Lean evidence capture locally, use `python scripts/capture_phase_d.py` from the repository root. The `--with-tex` option attempts a separate manuscript PDF build only when Tectonic is available.

The PowerShell collectors `scripts/capture_phase_a.ps1`, `scripts/capture_phase_b.ps1` and `scripts/capture_phase_c.ps1` retain separate Lean verification artifacts; the Python `scripts/capture_phase_d.py` collector independently checks the reference model and repeats all 56 theorem audits. All accepted source revisions and dependencies are archived. Empirical validity remains outside these tests.

## Reproduce the artifact

The reference implementation uses only the Python standard library. Python 3.10 or
newer is recommended.

```bash
# Mathematical/unit checks
python3 -m unittest discover -v

# Machine-readable invariant report
python3 scripts/validate_model.py

# Run all synthetic scenarios and write decomposed CSV/JSON outputs
python3 scripts/run_scenarios.py
```

To compile the manuscript with a local TeX runtime:

```bash
tectonic --outdir paper/build paper/CRM_revised.tex
```

The Codex LaTeX environment’s bundled Tectonic 0.17.0 runtime has been smoke-tested
against this source. The build may emit ordinary first-pass cross-reference warnings
while Tectonic resolves references; the final PDF is produced at
`paper/build/CRM_revised.pdf`. A full TeX Live installation is not required for this
source.

## Raw-evidence pilot and baseline structure (research increment)

The additional [operational measurement pilot](docs/OPERATIONAL_MEASUREMENT_PILOT.md) translates 15 **fictional scoped raw-evidence** counts, time quantiles and ordinal consequence levels into normalized inputs under a **versioned, intentionally uncalibrated** profile. Each record includes an owner, evidence ID, source reference, observation timestamp and verification assertion. The adapter computes the unchanged CRPI decomposition and declared prior-stock transition; if any required evidence is missing, stale, unverified or undersampled, it returns **a feasible residual interval but no point-valued CRPI**. Coverage is scored separately from modeled posture and must not be treated as confidence.

```bash
python3 scripts/run_operational_pilot.py --input data/examples/operational_pilot_case.json
python3 scripts/compare_operational_baselines.py --check verification/measurement_pilot_structural_results.json
python3 -m unittest discover -v
```

The [initial structural baseline experiment](verification/MEASUREMENT_PILOT_REPORT.md) compares 600 invented normalized configurations and 5,000 synthetic score pairs against stateless instantaneous residual, a simple additive proxy, and geometric-TE ablation. **Rank reversals are not accuracy, predictive superiority or empirical validation.** Organizational calibration and prospectively observed security outcomes remain future research under the [study protocol](docs/EMPIRICAL_VALIDATION_STUDY_PROTOCOL.md). The pilot now has **owner-local Windows acceptance**: [37/37 Python tests](verification/MEASUREMENT_PILOT_WINDOWS_ACCEPTANCE.md), exact fictional fixture output and archived 600-scope baseline reproduction. The [measurement report](verification/MEASUREMENT_PILOT_REPORT.md) records the findings and constraints. This is provisional synthetic research—not independent verification of organizational source data—and is not a new manuscript revision; the existing 41-page PDF remains the accepted publication artifact.

## Organizational pilot partner qualification (pre-data collection)

The [participant brief](docs/PILOT_PARTICIPATION_BRIEF.md) and [partner screening worksheet](docs/PILOT_PARTNER_FEASIBILITY_SCREENING.md) are **public, non-sensitive, unsent** research outreach materials. Before collecting any operational evidence, the [15-input measurement review charter](docs/PILOT_15_INPUT_FIELD_AUDIT.md) requires independent numerator/denominator and construct-validity review, the [outcome decision record](docs/PILOT_OUTCOME_FEASIBILITY_DECISION.md) requires an independently adjudicated prospectively defined endpoint, and the [private governance/authorization pack](docs/PILOT_PRIVATE_WORKSPACE_AND_AUTHORIZATION.md) requires an organization-approved workspace and human/contractual approvals. These are **decision aids**, not signed agreements, an IRB determination or an active study.

The preregistration template remains deliberately **not ready** (`--require-ready` should exit `2`). Issue #9 stays **OPEN** until a participant with authority is selected, an appropriate private study environment exists, the data-use/ethics determination is obtained, and the measurement/outcome/holdout design is frozen under independent review. No current CRPI score is claimed as empirically validated.

## Prospective validation: study preflight, not data collection

[Issue #9](https://github.com/jmsbooth/cyber-risk-posture-model/issues/9) tracks the open **organizational measurement-validity** study. The [readiness pack](docs/PROSPECTIVE_PILOT_STARTER_PACK.md) adds a privacy-conscious preregistration template and standard-library validator. The example deliberately **fails** mandatory intake-readiness gates; no participant approvals, real source records, or independent outcomes exist in this repository.

```bash
python scripts/check_pilot_readiness.py config/prospective_pilot_registration.example.json
python scripts/check_pilot_readiness.py config/prospective_pilot_registration.example.json --require-ready
```

The first command returns a structurally valid **draft**; the second exits **2** because research approvals, prespecified outcomes and prospective holdout requirements are missing. An eventual `documentary_gates_complete: true` value would describe **self-attested manifest completeness**, never human/legal authorization or scientific validation. Existing synthetic pilot and the accepted manuscript are unchanged.

## Synthetic stress testing and operational input readiness

The reference runner evaluates **15 already normalized primitive inputs**, not unprocessed vulnerability, business-impact or security-operation records. The new [operational input contract](docs/CRPI_OPERATIONAL_INPUT_CONTRACT.md) distinguishes the algebraically minimal residual calculation from a decomposed, evidence-qualified organizational assessment. Raw metric denominators, normalization bounds, measurement owners, and organizational calibration remain open implementation work.

An additional [fixed-seed, 12,000-draw stress experiment](verification/STRESS_TEST_REPORT.md) tested missingness, risk-correlated omitted evidence, profile-dependent rankings, nonabsorbing zero behavior, time-order aliasing, cold start and output masking under the illustrative profile. The results are **synthetic diagnostics of mathematical semantics**, not field validation or validated decision thresholds.

To regenerate and inspect those findings from the repository root:

```bash
python3 scripts/run_stress_tests.py --check verification/stress_test_results.json
python3 -m unittest discover -v
```

The [revised research manuscript](paper/build/CRM_revised.pdf) includes the accepted operational-input and stress-test sections. Tectonic 0.17.0 compilation, the exact Windows/GitHub/uploaded binary SHA-256 comparison and **41/41-page visual inspection** all passed; the [PDF QA record](verification/PUBLICATION_PDF_QA_PR7.md) and [Windows stress-test replay record](verification/STRESS_WINDOWS_REPLAY.md) preserve their separate acceptance evidence. The earlier 39-page PDF was a distinct manuscript version.

## Synthetic use cases

`data/examples/scenarios.csv` intentionally exercises different model behaviors:

- `baseline` — stable posture and coverage;
- `threat_surge` — increased external and internal threat exposure raises hazard;
- `operational_recovery` — CM and SOE improve, reducing current posture while the
  persistent stock dissipates more slowly;
- `resilience_gap` — weakened resilience increases consequence-sensitive residual
  posture; and
- `evidence_gap` — model values remain calculable, but low availability-domain
  consequence/resilience coverage makes the final qualification `restricted`.

The scenario runner writes `artifacts/example_results.csv` and
`artifacts/example_summary.json`. These outputs are intentionally ignored by Git so
that every run is regenerated from the tracked inputs and profile. Each row includes
the scalar RRAS report, domain-specific resilience projections, decomposed CRPI state,
and three coverage diagnostics: aggregate coverage, minimum Tier-2 coverage, and
governing-path coverage (`coverage_gov`).

With the tracked illustrative profile, a run produces the following headline values:

| Scenario | Initial CRPI | Peak CRPI | Final CRPI | Coverage qualification |
| --- | ---: | ---: | ---: | --- |
| baseline | 0.160 | 0.160 | 0.160 | qualified |
| threat_surge | 0.133 | 0.248 | 0.167 | qualified |
| operational_recovery | 0.287 | 0.287 | 0.096 | qualified |
| resilience_gap | 0.157 | 0.212 | 0.180 | qualified |
| evidence_gap | 0.167 | 0.170 | 0.170 | restricted |

These are synthetic behavior demonstrations under `illustrative-v0.1`; they are not
organizational measurements.

## Repository layout

```text
paper/                 Manuscript source and local PDF build directory
models/                Dependency-light CRPI equations and validation helpers
config/                Versioned illustrative calibration profile
data/examples/         Synthetic, non-sensitive scenario inputs
scripts/               Reproducibility entry points
tests/                 Mathematical and statistical behavior checks
artifacts/              Local generated outputs (ignored)
```

## Validation boundary

The included checks cover boundedness, directional behavior, zero-safe aggregation,
consequence-specific resilience, exact-update cadence consistency, and deterministic
bootstrap plumbing for synthetic scenario summaries. They do not establish that CRPI
predicts incidents, loss, or breach probability.

Empirical validation remains a separate research phase and should use governed
historical or prospective organizational data, comparison with simpler additive
baselines, uncertainty propagation, calibration stability checks, and explicit
outcome definitions. The governing-path coverage gate is a hard evidence-completeness
diagnostic: it prevents scalar RRAS or CS coverage from hiding an unobserved consequence
or resilience domain. Coverage qualifies a result; it does not multiply or otherwise
change CRPI. Coverage is not a statistical confidence interval.

## Calibration and security posture

All parameters that can change interpretation are explicit and versioned in the
calibration profile: model/version identity, time unit, governed domain set, domain
weights, resilience primitive definitions, domain-projection weights `a_j`, mitigability
factors `rho_j`, normalization bounds, smoothing and regularization parameters,
missing-data and temporal-initialization policies, and evidence gates. Historical
outputs should remain associated with the profile that produced them; longitudinal or
cross-organizational comparisons require the same profile or an explicitly documented
recalculation. Do not place credentials, tokens, raw sensitive telemetry, or production
data in this repository.

## Citation

If you use the manuscript or reference implementation, cite:

> Booth, James. *A Dynamic, Decomposable Operational Cyber Risk Posture Index*.
> Research manuscript and reproducible reference implementation, 2026.

Before submission, adapt `paper/CRM_revised.tex` to the target venue’s template,
bibliography requirements, page limits, and artifact-availability policy.
