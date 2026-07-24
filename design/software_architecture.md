# Software Architecture — VitalSentinel™ Core Monitoring Library

Doc ID: VS-ARCH-001 · Rev: C · Date: 2025-08-14
Software system: VitalSentinel 1.4.x · IEC 62304 Class B

## 1. Overview

The library is a single-process, pipeline-style monitoring core. It is
embedded by the monitoring service (not in this repository) which owns the
gateway network interface and the nurse-station transport.

## 2. Software items (IEC 62304 decomposition)

| Item | Class | Module | Responsibility |
|------|-------|--------|----------------|
| VS-SW-110 | B | `vitalsentinel.vitals` | Reading domain model, plausibility screen |
| VS-SW-111 | B | `vitalsentinel.config` | Versioned config loading, fail-safe startup |
| VS-SW-112 | A | `vitalsentinel.thresholds` | Threshold profile value object + integrity |
| VS-SW-113 | B | `vitalsentinel.validation` | Pre-alert validation gate, safe-range flags |
| VS-SW-114 | **B (safety-relevant)** | `vitalsentinel.alerts.engine` | **All threshold comparisons (REQ-024)** |
| VS-SW-115 | A | `vitalsentinel.alerts.alert` | Alert value object, priority model |
| VS-SW-120 | B | `vitalsentinel.alerts.suppression` | Duplicate suppression cooldown |
| VS-SW-121 | A | `vitalsentinel.alerts.notifier` | Dispatch to sinks (bench stub until SYS-009) |
| VS-SW-130 | B | `vitalsentinel.monitor` | Pipeline orchestration |

## 3. Module map

```
                configs/*.json
                      |
                      v
              config.loader  -->  VitalThresholds
                                      |
 gateway feed                         |
      |                               |
      v                               v
 VitalSignReading -----> ReadingValidator (plausibility, safe-range flags)
                              | plausible
                              v
                        AlertEngine  <== single point of threshold
                              |            comparison (VS-SW-114)
                              v
                       AlertSuppressor (REQ-021 cooldown)
                              |
                              v
                          Notifier ---> nurse station / pager / audit log
```

## 4. Data flow (per reading)

1. Ingestion creates an immutable `VitalSignReading` (UTC timestamped).
2. `ReadingValidator` screens plausibility; implausible readings are
   dropped and audit-flagged (REQ-023) and never reach the alert engine.
3. `AlertEngine.evaluate` runs the four per-parameter checks and returns
   zero or more `Alert` objects. **All boundary semantics are enforced
   here and here alone** (REQ-024); the validation gate's safe-range flags
   (REQ-019) are informational and must agree with the engine by
   construction, since both derive from REQ-020.
4. `AlertSuppressor` applies the per-(patient, parameter) cooldown.
5. `Notifier` dispatches surviving alerts per the routing table.

## 5. Configuration management

Threshold profiles and the routing table are versioned JSON under
`configs/`, released through the same change-control workflow as code.
The loader fails safe on any schema or integrity error (REQ-005).

## 6. Error handling and safe state

- Config invalid → refuse to start (REQ-005).
- Reading implausible → drop + audit flag (REQ-023).
- Sink unavailable → alert retained in `Notifier.sent` and logged; retry
  is the embedding service's responsibility (SYS-007).

## 7. Known architectural tensions

- REQ-024 concentrates all comparisons in VS-SW-114, but REQ-019 flags
  are computed in VS-SW-113 with a parallel helper (`range_checks`). The
  two are required to implement identical boundary semantics; divergence
  would surface as dashboard/bedside disagreement (see KI-007). A
  consolidation refactor is proposed for 1.5.0 (VS-1301) — deferred until
  CAPA-2025-014 closes so as not to confound the investigation.
