# Hazard Log — VitalSentinel™

Doc ID: VS-HAZ-001 · Rev: B · Companion to VS-RA-001 (risk analysis).

| Hazard ID | Hazard | Linked risks | Status |
|-----------|--------|--------------|--------|
| HAZ-001 | Loss / corruption of vital-sign data in transit | RISK-002 | Mitigated — monitored |
| HAZ-002 | Erroneous threshold comparison at configured limits | RISK-003, RISK-004, RISK-008 | **Under investigation (CAPA-2025-014)** |
| HAZ-003 | Alert delivery failure at notification sinks | RISK-002 | Mitigated |
| HAZ-004 | Configuration error (thresholds, routing) | RISK-007 | Mitigated |
| HAZ-005 | Excessive alerting (nuisance) | RISK-006, RISK-009 | Mitigated |
| HAZ-006 | Stale or missing patient context for an alert | RISK-002, RISK-010 | Mitigated — monitored |

## Review history

- 2025-08-14 (rev A→B): RISK-006 probability lowered 4→3 post 1.4.0 field
  data; suppression effectiveness confirmed.
- 2026-02-09: HAZ-002 moved to "under investigation" following VSR-VS-2025-007
  results (TC-014 FAIL, TC-016 PARTIAL) and KI-007 field reports. No change
  to risk ratings until CAPA-2025-014 root cause is approved.
