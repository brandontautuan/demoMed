# VitalSentinel — Requirements Traceability Matrix (excerpt)

Doc ID: VS-TM-001 · Rev: C · Generated for release 1.4.2
Full matrix lives in the ALM tool; this excerpt covers the alerting chain.

| Req | Title | Risk | Design item | Code module | Protocol case | Automated test |
|-----|-------|------|-------------|-------------|---------------|----------------|
| REQ-010 | Evaluate every reading | RISK-002 | VS-SDS-114 §3 | `alerts/engine.py` | TC-010 | `test_alert_engine.py` (class TestHeartRate) |
| REQ-014 | Tachycardia HIGH alert (≥ max) | RISK-003 | VS-SDS-114 §4.1 | `alerts/engine.py::_check_heart_rate` | TC-010, TC-014, TC-016 | `test_hr_exactly_at_max_raises_high_alert`, `test_tachy_sweep_at_and_above_max_alerts`, `test_boundary_hr_reading_dispatches_high_alert`, `test_tc014_*`, `test_tc016_*` |
| REQ-015 | Bradycardia HIGH alert (< min) | RISK-004 | VS-SDS-114 §4.1 | `alerts/engine.py::_check_heart_rate` | TC-011 | `test_hr_below_min_raises_high_alert` |
| REQ-016 | Hypoxemia CRITICAL alert | RISK-005 | VS-SDS-114 §4.2 | `alerts/engine.py::_check_spo2` | TC-012 | `test_spo2_below_min_raises_critical` |
| REQ-017 | SBP / RR MEDIUM alerts | RISK-008 | VS-SDS-114 §4.3 | `alerts/engine.py` | TC-013 | `test_sbp_above_max_raises_medium`, `test_rr_above_max_raises_medium` |
| REQ-018 | Plausibility screen before alerting | RISK-009 | VS-ARCH-001 §4 | `validation/validator.py`, `vitals.py` | TC-018 | `TestPlausibility` |
| REQ-019 | Safe-range flags for dashboard | RISK-003 (info) | VS-ARCH-001 §4 | `validation/range_checks.py` | TC-019 | `test_range_checks.py`, `TestSafeRangeFlags` |
| REQ-020 | Boundary semantics (upper ≥) | RISK-003 | VS-SDS-114 §5 | `alerts/engine.py`, `validation/range_checks.py` | TC-014, TC-015, TC-016 | boundary tests above |
| REQ-021 | Duplicate suppression (5 min) | RISK-006 | VS-SDS-120 | `alerts/suppression.py` | TC-017 | `test_suppression.py`, `test_sustained_tachy_dispatches_once_per_cooldown` |
| REQ-023 | Implausible readings dropped | RISK-009 | VS-ARCH-001 §4 | `monitor.py` | TC-018 | `test_implausible_reading_never_reaches_engine` |

## Open traceability concerns

- REQ-014 / REQ-020: protocol case **TC-014 failing**, **TC-016 partial** in
  VSR-VS-2025-007 (deviation DEV-2026-002, CAPA-2025-014, KI-007).
  Mitigation for RISK-003 is therefore **not fully evidenced** on the 1.4.x
  line. Residual-risk re-assessment in progress.
