# VitalSentinel™ Patient Monitoring Platform

**Meridian Biosignals, Inc.** — Core monitoring library for the VitalSentinel
Software as a Medical Device (SaMD) platform.

VitalSentinel continuously evaluates patient vital signs (heart rate, SpO₂,
non-invasive blood pressure, respiratory rate) against configurable safety
threshold profiles and raises prioritized alerts for clinician notification.

- Regulatory framework: IEC 62304 (Class B software), ISO 14971, FDA
  *Content of Premarket Submissions for Device Software Functions* (2023)
- Software version: **1.4.2** — see [CHANGELOG.md](CHANGELOG.md)
- Software requirements: [requirements/software_requirements_spec.md](requirements/software_requirements_spec.md)
- Architecture: [design/software_architecture.md](design/software_architecture.md)
- Risk analysis: [risk/risk_analysis.md](risk/risk_analysis.md)
- Known issues: [docs/known_issues.md](docs/known_issues.md)

## Repository layout

    src/vitalsentinel/   core library (alert engine, validation, monitor pipeline)
    tests/               unit + integration tests (pytest)
    requirements/        system & software requirements specifications
    risk/                ISO 14971 risk analysis and hazard log
    validation/          validation protocol (VTP) and summary reports (VSR)
    design/              architecture, detailed design, design history snippets
    configs/             versioned threshold profiles and alert routing tables
    docs/                known issues, traceability matrix, manual excerpts

## Quick start (development bench)

    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python -m pytest tests/

## Safety note

Threshold comparison semantics are **normative** and defined by REQ-020
(SRS §3.2). The comparison operators in `src/vitalsentinel/alerts/engine.py`
and `src/vitalsentinel/validation/range_checks.py` are safety-relevant code
(software item VS-SW-114, IEC 62304 Class B). Any change to them requires
design-control review and re-execution of the boundary validation suite
(TC-014 … TC-016). See `design/alert_engine_design.md`.

---
*This is a fictional demonstration repository. Meridian Biosignals, Inc. and
VitalSentinel are not a real company or product, and nothing in this
repository is a medical device or intended for clinical use.*
