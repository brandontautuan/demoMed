# Changelog

All notable changes to the VitalSentinel core monitoring library.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
this project adheres to semantic versioning under design control.

## [1.4.2] — 2026-02-09

### Fixed
- SpO₂ sensor dropout no longer emits duplicate CRITICAL alerts after
  signal recovery (VS-1204).
- Audit log timestamps now rendered in UTC consistently (REQ-004).

### Known issues
- **KI-007 (open):** intermittent missed tachycardia alert reported at/near
  the configured heart-rate limit. Under investigation — see
  `docs/known_issues.md`, VS-1187, CAPA-2025-014. Root cause not yet
  determined.

## [1.4.1] — 2025-11-21

### Fixed
- Alert cooldown timer no longer resets on gateway reconnect, which could
  suppress legitimate repeat alerts (VS-1191).

### Known issues
- Added **KI-007**: field reports of intermittent missed tachy alerts at
  boundary values (first report 2025-10-30, St. Aurelia eval site, v1.4.0).
  Not reproducible in the sim lab; suspected gateway sampling race.

## [1.4.0] — 2025-08-14

### Added
- Pediatric threshold profile (REQ-022, `configs/pediatric_thresholds.json`).
- Supervisor-dashboard safe-range flags from the validation gate (REQ-019).

### Changed
- Alert routing externalized to `configs/alert_routing.json` (REQ-003).
- `ReadingValidator` now annotates every reading with safe-range flags for
  the trend recorder.

## [1.3.0] — 2025-03-02

### Changed
- Alert engine refactor for readability and unit-test isolation
  (DHF-2025-004, VS-1103). **No intended behavior change** — comparison
  logic carried over from the pre-refactor module per author note;
  reviewers confirmed by inspection.

### Fixed
- Notifier no longer drops LOW-priority alerts when routing table omits an
  entry (falls back to `local_log`).

## [1.2.0] — 2024-10-06

### Added
- Duplicate-alert suppression with per-parameter 5-minute cooldown
  (REQ-021).
- Deterministic `VitalsSimulator` for bench testing and CI.

### Fixed
- Implausible signal spikes (e.g., HR=0 during lead-off) no longer reach
  the alert engine (REQ-018, REQ-023).

## [1.1.0] — 2024-06-20

### Added
- Respiratory-rate threshold checks (REQ-017 family extended).
- JSON threshold profile loader with fail-safe startup (REQ-005).

### Changed
- Boundary semantics for all upper limits formally decided as **inclusive**
  (value at the limit is a breach) following clinical review — see
  DHF-2024-018 and REQ-020.

## [1.0.0] — 2024-02-26

### Added
- Initial release: HR / SpO₂ / NIBP threshold alerting, priority model,
  notifier stub, audit logging.
