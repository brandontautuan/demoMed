# Validation Summary Report — VSR-VS-2025-007

Doc ID: VSR-VS-2025-007 · Run date: 2026-02-09
Protocol: VTP-VS-2025-003 rev B · Build under test: **1.4.2**
Executed by: T. Okafor (QA) · Bench rig: VS-BENCH-03

## Results

| Case | Result | Notes |
|------|--------|-------|
| TC-001 | PASS | |
| TC-002 | PASS | |
| TC-003 | PASS | |
| TC-010 | PASS | |
| TC-011 | PASS | |
| TC-012 | PASS | |
| TC-013 | PASS | |
| **TC-014** | **FAIL** | HR pinned at exactly 120.0 bpm produced **no alert**. Expected HIGH alert per REQ-014/REQ-020. Deviation DEV-2026-002 opened. |
| TC-015 | PASS | |
| **TC-016** | **PARTIAL** | 125.0 and 140.0 bpm points alerted; **120.0 bpm point did not**. Same deviation DEV-2026-002. |
| TC-017 | PASS | |
| TC-018 | PASS | |
| TC-019 | PASS | Automated range-check case for the upper boundary also red (same deviation). |

## Disposition

- **Release 1.4.2 shipped 2026-02-09** with open deviation DEV-2026-002 and
  known issue KI-007, per QA risk review: no adverse events reported; eval
  sites run parallel legacy monitoring; interim workaround deployed
  (configure `heart_rate_max` 1 bpm below clinical target, SB-2025-11).
- CAPA-2025-014 opened 2025-12-18. Root cause **not yet determined**.
  Field behavior is intermittent across units and runs; the bench failure
  at the 120.0 bpm point is consistent in automated runs but was initially
  attributed to simulator timestamp drift (bench note BN-2025-083).
  Current working theory: gateway sampling/rounding race delivering
  boundary values inconsistently. Gateway firmware 3.2 raw-value logging
  expected to confirm.
- RISK-003 mitigation evidence is incomplete until TC-014/TC-016 pass;
  residual-risk re-assessment in progress (VS-RA-001 note).
- QA directive (tokafor, 2025-12-02): boundary tests must NOT be marked
  xfail or quarantined; the failure remains visible in CI until CAPA close.

## Approval

- QA: T. Okafor — 2026-02-09
- Engineering: M. Rodriguez — 2026-02-09
- Regulatory/Clinical: P. Natarajan — 2026-02-10
