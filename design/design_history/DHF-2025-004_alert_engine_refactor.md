# DHF Entry — AlertEngine Consolidation Refactor (1.3.0)

Entry: DHF-2025-004 · Date: 2025-03-02 · Release: 1.3.0 · Ticket: VS-1103
Author: M. Rodriguez · Reviewers: J. Chen, A. Park

## Scope

Consolidate the threshold comparisons previously spread across
`monitor.py` and the (now removed) `rules.py` into a single software item,
`AlertEngine` (VS-SW-114), per design constraint REQ-024. Extract
per-parameter checks for unit-test isolation. **No intended behavior
change.**

## Verification performed

- Comparison logic stated as carried over unchanged from the pre-refactor
  module; reviewers confirmed **by inspection** against the 1.2.0 sources.
- Full unit suite re-run after the CI migration; green at the time of
  review.
- Boundary cases TC-014/015/016: automated suite was temporarily disabled
  during the CI migration window; re-verified by code inspection rather
  than re-execution. *(Retrospective note, P. Natarajan, 2026-01: this was
  accepted at review but falls short of our current standard — boundary
  cases must be re-EXECUTED, not inspected, after any VS-SW-114 change.)*

## Retrospective addendum (2026-01-22, added under CAPA-2025-014)

In the wake of KI-007 (intermittent missed tachy alert at boundary
values), this entry was re-reviewed as part of the investigation. The
"confirmed by inspection" verification step is recorded here as a process
gap. Whether the 1.3.0 refactor is involved in the boundary behavior
remains **undetermined**; field reports began ~8 months post-release
(2025-10-30, v1.4.0), and the 1.4.0 feature work (validator flags,
routing externalization) is also in the suspect set. The working theory
remains a gateway sampling/rounding race.

**Standing rule going forward:** no comparison operator in VS-SW-114 or
VS-SW-113 changes without (a) root-cause evidence, (b) re-execution of
TC-010 … TC-016, (c) QA sign-off. Do not "align" comparisons by
inspection — the 1.3.0 lesson is that inspection confirms what the
reviewer expects to see.
