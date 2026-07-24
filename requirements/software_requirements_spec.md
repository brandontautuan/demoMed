# Software Requirements Specification — VitalSentinel™ Core Monitoring Library

Doc ID: VS-SRS-001 · Rev: D · Date: 2025-08-14
Product: VitalSentinel SaMD Platform, software release 1.4.x
Company: Meridian Biosignals, Inc.
Applicable standards: IEC 62304 (Class B), ISO 14971, FDA *Content of
Premarket Submissions for Device Software Functions* (June 2023)

## 1. Purpose

This specification defines the software requirements for the VitalSentinel
core monitoring library: continuous evaluation of patient vital signs
against configurable safety threshold profiles and generation of
prioritized clinician alerts.

## 2. Definitions

- **Threshold profile** — versioned, per-population set of safety limits
  (e.g., `adult_default`, `pediatric_general`).
- **Breach** — a measured value crossing a configured limit, per the
  boundary semantics of REQ-020.
- **Reading** — one sampled vital-signs frame (HR, SpO₂, NIBP, RR).

## 3. Requirements

### 3.1 General and configuration

- **REQ-001** The software shall ingest vital-sign readings from the
  bedside gateway feed at a rate of at least 1 Hz per monitored patient.
- **REQ-002** All readings and alerts shall be timestamped in UTC.
- **REQ-003** All threshold and routing configuration shall be loaded from
  versioned JSON files under configuration control (`configs/`).
- **REQ-004** The software shall write an audit log record for every alert
  raised, suppressed, and dispatched.
- **REQ-005** If configuration is missing, malformed, or internally
  inconsistent, the software shall fail safe: refuse to start and raise a
  configuration error. Partial thresholds shall never be applied.

### 3.2 Threshold alerting (safety-relevant; software item VS-SW-114)

- **REQ-010** The software shall evaluate every plausible reading against
  the active threshold profile.
- **REQ-011** Alert generation latency shall not exceed 2 seconds from
  reading receipt.
- **REQ-012** Each alert shall contain: parameter, measured value,
  breached threshold, priority, and a clinician-readable message.
- **REQ-013** Alert priorities shall be LOW, MEDIUM, HIGH, CRITICAL and
  shall determine routing per `configs/alert_routing.json`.
- **REQ-014** The software shall raise a **HIGH**-priority alert when the
  measured heart rate is **greater than or equal to** the configured
  maximum heart rate threshold (`heart_rate_max`, default 120 bpm).
  *(Traces: RISK-003; TC-010, TC-014, TC-016.)*
- **REQ-015** The software shall raise a **HIGH**-priority alert when the
  measured heart rate is strictly below the configured minimum heart rate
  threshold (`heart_rate_min`, default 40 bpm). *(Traces: RISK-004; TC-011.)*
- **REQ-016** The software shall raise a **CRITICAL**-priority alert when
  SpO₂ is strictly below the configured minimum (default 90%).
  *(Traces: RISK-005; TC-012.)*
- **REQ-017** The software shall raise a **MEDIUM**-priority alert when
  systolic blood pressure or respiratory rate breaches its configured
  limits. *(Traces: RISK-008; TC-013.)*
- **REQ-018** The software shall screen every reading for physiological
  plausibility before alert evaluation.
- **REQ-019** The software shall flag any reading outside the configured
  safe ranges for the supervisor dashboard and trend recorder.
- **REQ-020** **Boundary semantics (normative).** For every upper limit in
  this specification, a measured value **equal to the limit is a breach**
  (comparison is inclusive: `value >= limit`). For every lower limit, a
  breach occurs only strictly below the limit (`value < limit`). These
  semantics were decided under clinical review for conservatism
  (DHF-2024-018) and are reflected in the user manual §6.2 (VS-UM-001).

### 3.3 Alert management

- **REQ-021** Repeat alerts for the same patient and parameter shall be
  suppressed for a 5-minute cooldown window. *(Traces: RISK-006; TC-017.)*
- **REQ-022** The software shall support distinct threshold profiles per
  patient population (adult, pediatric).
- **REQ-023** Implausible readings shall be dropped before alert
  evaluation and flagged in the audit log. *(Traces: RISK-009; TC-018.)*
- **REQ-024** *(design constraint)* All threshold comparisons shall be
  implemented in a single software item (VS-SW-114, `AlertEngine`) so that
  boundary semantics have exactly one point of enforcement.
