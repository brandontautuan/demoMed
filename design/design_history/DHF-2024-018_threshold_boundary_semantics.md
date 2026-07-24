# DHF Entry — Threshold Boundary Semantics Decision

Entry: DHF-2024-018 · Date: 2024-06-12 · Release: 1.1.0
Attendees: M. Rodriguez (Eng), J. Chen (Eng), Dr. S. Lindqvist (Clinical),
P. Natarajan (RA/QA)

## Question

When a measured vital equals a configured threshold exactly (e.g., HR of
exactly 120 bpm against a 120 bpm max), does the system alert?

## Options considered

1. **Inclusive upper bound (`>=`)** — value at the limit breaches.
2. **Exclusive upper bound (`>`)** — value at the limit is safe; only
   strictly-greater values breach.

## Decision

**Option 1 — inclusive upper bound for all upper limits** (and strict
comparison for lower limits, i.e., breach only strictly below the min).

Rationale (Dr. Lindqvist): conservatism at the boundary costs at most an
occasional nuisance alert, while an exclusive bound silently withholds an
alert for a patient sustained exactly at the clinical action limit.
Boundary values are not rare in practice: gateways quantize to whole bpm,
so sustained values sit *on* integer limits frequently.

## Actions

- [x] SRS updated: REQ-014 wording "greater than or equal to"; REQ-020
      added as the normative boundary-semantics requirement (rev B).
- [x] User manual §6.2 aligned: "reaches or exceeds" (VS-UM-001 rev B).
- [x] Validation protocol extended with boundary cases TC-014/015/016.
- [x] Design constraint REQ-024: single point of enforcement in VS-SW-114.

## Notes

Chen flagged that several comparison sites existed in the 1.0.x code and
that consolidation (REQ-024) should land before any future semantics
change — later completed in the 1.3.0 refactor (see DHF-2025-004).
