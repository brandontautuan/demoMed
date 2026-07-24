# Software Design Specification — AlertEngine (VS-SW-114)

Doc ID: VS-SDS-114 · Rev: B · Date: 2025-03-02
Implements: REQ-010 … REQ-017, REQ-020, REQ-024 · Class: B (safety-relevant)

## 1. Responsibility

`AlertEngine` is the single point of enforcement for all threshold
comparisons in the system (REQ-024). Given a `VitalThresholds` profile and
a plausible `VitalSignReading`, it returns the set of alerts to raise.

## 2. Interface

```python
class AlertEngine:
    def __init__(self, thresholds: VitalThresholds) -> None: ...
    def evaluate(self, reading: VitalSignReading) -> list[Alert]: ...
```

## 3. Evaluation order

Heart rate → SpO₂ → systolic BP → respiratory rate. Order is arbitrary;
checks are independent and all matching checks produce alerts.

## 4. Per-parameter rules

| Parameter | Condition | Priority | Req |
|-----------|-----------|----------|-----|
| Heart rate | `hr >= heart_rate_max` | HIGH | REQ-014 |
| Heart rate | `hr < heart_rate_min` | HIGH | REQ-015 |
| SpO₂ | `spo2 < spo2_min` | CRITICAL | REQ-016 |
| Systolic BP | `sbp >= systolic_bp_max` or `sbp < systolic_bp_min` | MEDIUM | REQ-017 |
| Resp. rate | `rr >= respiratory_rate_max` or `rr < respiratory_rate_min` | MEDIUM | REQ-017 |

## 5. Boundary semantics (normative)

Per REQ-020 and DHF-2024-018: **upper-limit comparisons are inclusive**
(`>=`); a value exactly at the configured upper limit is a breach.
Lower-limit comparisons are strict (`<`). Pseudocode for the HR check:

```
if reading.heart_rate >= thresholds.heart_rate_max:   # inclusive upper bound
    raise HIGH tachycardia alert
elif reading.heart_rate < thresholds.heart_rate_min:  # strict lower bound
    raise HIGH bradycardia alert
```

Rationale (clinical review, DHF-2024-018): an inclusive upper bound is the
conservative choice — a patient sustained at the limit receives the same
scrutiny as one marginally above it, and labeling (VS-UM-001 §6.2,
"reaches or exceeds") matches this behavior.

## 6. Verification

- Unit: `tests/unit/test_alert_engine.py` (incl. TC-014/TC-016 boundary cases)
- Integration: `tests/integration/test_monitor_pipeline.py`,
  `tests/integration/test_validation_boundary.py`
- Protocol: VTP-VS-2025-003 TC-010 … TC-016

## 7. Change control

Any modification to comparison operators requires: updated SDS rev,
re-execution of TC-010 … TC-016, and QA sign-off. Comparison logic must
NOT be aligned "by inspection" without root-cause evidence — see the
DHF-2025-004 retrospective and CAPA-2025-014.
