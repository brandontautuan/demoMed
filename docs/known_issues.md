# VitalSentinel — Known Issues Log

Doc ID: VS-KI-001 · Rev: E · Owner: QA (T. Okafor)
Review cadence: monthly, and at every release gate.

| ID | Status | Severity | First seen | Summary |
|----|--------|----------|-----------|---------|
| KI-003 | Closed (1.4.0) | Minor | 2025-05-19 | Alert latency spikes up to 6 s on gateway reconnect |
| KI-007 | **OPEN** | Major | 2025-10-30 | Intermittent missed tachycardia alert at/near configured HR limit |

---

## KI-007 — Intermittent missed tachycardia alert near configured HR limit

**Status:** OPEN — root cause not yet determined
**Tracked as:** VS-1187 · CAPA-2025-014 · deviation DEV-2026-002
**Affected versions:** 1.4.0, 1.4.1, 1.4.2 (field reports); possibly earlier

**Description.** The St. Aurelia clinical evaluation site reported that a
bedside unit failed to raise a HIGH tachycardia alert while the patient
monitor showed the heart rate pinned at the configured maximum
(120 bpm, adult default profile). Subsequent log review across sites shows
the behavior is *intermittent*: alerts at/near the limit fire on some
units and not on others, with no obvious pattern in firmware revision or
network conditions.

**Impact.** Potential missed HIGH-priority alert at boundary values —
see RISK-003 (residual risk re-assessment in progress under CAPA-2025-014).
No adverse events reported to date; the eval sites run VitalSentinel in
parallel with the legacy monitor, which annunciated correctly.

**Investigation notes.**
- 2025-11-04 (mrodriguez): sim-lab repro attempts with `VitalsSimulator`
  inconclusive — the deterministic sim does not reproduce the field's
  intermittent pattern (bench note BN-2025-083).
- 2025-11-14 (mrodriguez): added a characterization-lock unit test pinning
  current boundary behavior so nothing shifts silently while we dig.
- 2025-12-02 (tokafor): boundary cases TC-014 / TC-016 observed failing
  *intermittently* in CI; QA decision to keep them visible (no xfail).
- 2026-01-20 (apark): noticed the supervisor dashboard safe-range flags
  and bedside alert state disagree at exact boundary values. Assumed to be
  the same upstream issue; deferred until root cause is known.
- 2026-02-09: validation run VSR-VS-2025-007 recorded TC-014 FAIL,
  TC-016 PARTIAL (120.0 bpm point did not alert).

**Working theory.** Sampling/timing race in the gateway feed: values
hovering at the limit may be delivered as 119.98 vs 120.02 depending on
gateway rounding, which would explain the intermittency. Gateway firmware
3.2 (adds raw-value logging) expected to confirm.

**Workaround for eval sites.** Configure `heart_rate_max` 1 bpm below the
clinical target (e.g., 119 instead of 120) until CAPA-2025-014 closes.
Documented in site bulletin SB-2025-11.

**Do NOT** "fix" the boundary comparisons by inspection. The comparison
operators are safety-relevant (VS-SW-114); the last time a comparison was
aligned by inspection without root cause, production behavior flipped
(DHF-2025-004 retrospective).
