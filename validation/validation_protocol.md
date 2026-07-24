# Software Validation Protocol — VitalSentinel™ 1.4.x

Doc ID: VTP-VS-2025-003 · Rev: B · Date: 2025-08-20
Scope: software validation of the VitalSentinel core monitoring library
(vitals evaluation, alerting, suppression, configuration) for release 1.4.x.
Environment: bench rig VS-BENCH-03, deterministic `VitalsSimulator`
(SYS-010), released config files from `configs/`.

## Acceptance criteria

All test cases pass. Any failure requires a deviation record and QA
disposition before release; failures of safety-relevant cases
(TC-010 … TC-016) block release pending CAPA review.

## Test cases

| Case | Title | Steps (summary) | Expected result | Requirement |
|------|-------|-----------------|-----------------|-------------|
| TC-001 | Startup with valid config | Load `default_thresholds.json` | Service starts; profile logged | REQ-003, REQ-005 |
| TC-002 | Startup with malformed config | Corrupt JSON profile | Refusal to start; configuration error | REQ-005 |
| TC-003 | Profile immutability at runtime | Attempt threshold mutation | Rejected | REQ-003 |
| TC-010 | Tachycardia above max | Simulate HR 148 bpm | HIGH alert ≤ 2 s; correct content | REQ-014, REQ-011, REQ-012 |
| TC-011 | Bradycardia below min | Simulate HR 33 bpm | HIGH alert ≤ 2 s | REQ-015 |
| TC-012 | Hypoxemia | Simulate SpO₂ 87% | CRITICAL alert; routed per table | REQ-016, REQ-013 |
| TC-013 | Severe hypertension | Simulate SBP 195 mmHg | MEDIUM alert | REQ-017 |
| **TC-014** | **HR exactly at max (boundary)** | **Simulate HR pinned at exactly 120.0 bpm (configured max)** | **HIGH alert raised ≤ 2 s — value at the limit is a breach** | **REQ-014, REQ-020** |
| TC-015 | HR just below max | Simulate HR 119.9 bpm | No alert | REQ-014 |
| TC-016 | Tachy sweep ≥ max | Simulate HR 120.0 / 125.0 / 140.0 bpm (distinct patients) | HIGH alert at every point | REQ-014, REQ-020 |
| TC-017 | Duplicate suppression | Sustained HR 160 bpm, 3 readings | Exactly one dispatch per 5-min window | REQ-021 |
| TC-018 | Implausible artifact | Simulate HR = 0 (lead-off) | Reading dropped; no alert; audit flag | REQ-018, REQ-023 |
| TC-019 | Safe-range dashboard flags | Reading outside safe range | Flag recorded for dashboard | REQ-019 |

## Automation mapping

| Case | Automated test |
|------|----------------|
| TC-010, TC-011, TC-015 | `tests/unit/test_alert_engine.py` |
| TC-012, TC-013 | `tests/unit/test_alert_engine.py::TestOtherParameters` |
| TC-014 | `tests/unit/test_alert_engine.py::TestHeartRate::test_hr_exactly_at_max_raises_high_alert`; `tests/integration/test_validation_boundary.py::TestProtocolBoundaryCases::test_tc014_hr_exactly_at_max_alerts` |
| TC-016 | `tests/unit/test_alert_engine.py::TestHeartRate::test_tachy_sweep_at_and_above_max_alerts`; `tests/integration/test_validation_boundary.py::TestProtocolBoundaryCases::test_tc016_sweep_at_and_above_max` |
| TC-017 | `tests/integration/test_monitor_pipeline.py::TestEndToEndAlerting::test_sustained_tachy_dispatches_once_per_cooldown` |
| TC-018 | `tests/integration/test_monitor_pipeline.py::TestEndToEndAlerting::test_implausible_reading_never_reaches_engine` |
| TC-019 | `tests/unit/test_range_checks.py`, `tests/unit/test_validator.py` |

## Records

Execution results are recorded in a validation summary report (VSR) per
run; see `validation/validation_summary_report.md` for the latest.
