# Risk Analysis — VitalSentinel™ Core Monitoring Library

Doc ID: VS-RA-001 · Rev: C · Date: 2025-08-14
Process: ISO 14971:2019 · Risk acceptability per Meridian SOP-QA-007

Severity (S) 1–5: 5 = death/permanent harm. Probability (P) 1–5.
Risk = S × P; ≥ 15 unacceptable without mitigation, 8–14 ALARP review.

| ID | Hazard / hazardous situation | Foreseeable sequence | Harm | S | P | Initial | Mitigations (requirements) | Residual |
|----|------------------------------|----------------------|------|---|---|---------|-----------------------------|----------|
| RISK-001 | Sensor lead-off / signal dropout | Artifactual zero HR interpreted as asystole | Inappropriate alarm / alarm fatigue | 3 | 3 | 9 | REQ-018, REQ-023 | 4 (acceptable) |
| RISK-002 | Network latency or gateway backlog | Delayed alert delivery | Delayed intervention | 4 | 2 | 8 | REQ-011, SYS-005, SYS-006 | 4 (acceptable) |
| RISK-003 | **Missed tachycardia alert at threshold boundary** | HR sustained exactly at configured max; software treats boundary as safe; clinician not notified | Delayed treatment of tachyarrhythmia | 4 | 2 | 8 | REQ-014, REQ-020 (inclusive boundary), TC-014/TC-015/TC-016 boundary validation, VS-SW-114 code review | 4 (acceptable — **under re-assessment, see note**) |
| RISK-004 | Missed bradycardia alert | HR below min not detected | Delayed intervention | 4 | 2 | 8 | REQ-015, TC-011 | 4 (acceptable) |
| RISK-005 | Missed hypoxemia alert | SpO₂ below min not detected | Hypoxic injury | 5 | 2 | 10 | REQ-016, TC-012, CRITICAL routing REQ-013 | 5 (acceptable) |
| RISK-006 | Alarm fatigue | Flood of repeat alerts during sustained excursion desensitizes staff | Missed new alert among repeats | 3 | 4 | 12 | REQ-021 suppression, TC-017 | 6 (acceptable) |
| RISK-007 | Misconfigured thresholds | Wrong profile or corrupted config applied | Inappropriate alerting / missed alerting | 4 | 2 | 8 | REQ-003, REQ-005 fail-safe startup, REQ-022 | 4 (acceptable) |
| RISK-008 | Missed BP/RR excursion | Moderate-severity deterioration unnoticed | Delayed escalation | 3 | 3 | 9 | REQ-017, TC-013 | 6 (acceptable) |
| RISK-009 | Artifact spike interpreted as real | Single-sample spike triggers false tachy alert | Alarm fatigue, unnecessary intervention | 3 | 3 | 9 | REQ-018 plausibility screen | 3 (acceptable) |
| RISK-010 | Suppression hides true deterioration | Cooldown masks a worsening trend | Delayed re-notification | 3 | 2 | 6 | REQ-021 5-min cap, dashboard trend (REQ-019) | 4 (acceptable) |

## Notes

- **RISK-003 re-assessment (2026-02):** field reports (KI-007) and
  validation run VSR-VS-2025-007 (TC-014 FAIL, TC-016 PARTIAL) indicate
  the REQ-014/REQ-020 mitigation is not fully evidenced on the 1.4.x
  line. CAPA-2025-014 open; interim workaround deployed to eval sites
  (configure `heart_rate_max` 1 bpm below clinical target, site bulletin
  SB-2025-11). Probability rating under review pending root cause.
- RISK-009: plausibility screen is a gross-artifact filter only; it does
  not substitute for threshold validation.
