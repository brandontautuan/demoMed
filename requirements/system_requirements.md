# System Requirements — VitalSentinel™ Monitoring System

Doc ID: VS-SYS-001 · Rev: B · Date: 2025-08-14
Parent document for VS-SRS-001 (software requirements).

- **SYS-001** The system shall comprise: bedside sensor gateway, VitalSentinel
  software monitoring service, nurse-station display, and pager integration.
- **SYS-002** The gateway shall deliver vital-sign frames to the monitoring
  service at ≥ 1 Hz per patient over the hospital VLAN.
- **SYS-003** The system shall support concurrent monitoring of 24 patients
  per service instance.
- **SYS-004** End-to-end annunciation path: gateway → validation → alert
  evaluation → suppression → dispatch → nurse station / pager.
- **SYS-005** The nurse station shall display active alerts within 3 seconds
  of dispatch.
- **SYS-006** All system components shall log to a central audit store with
  synchronized UTC clocks (± 250 ms).
- **SYS-007** The system shall operate on hospital power with 10-minute UPS
  ride-through; alerts shall persist across service restarts.
- **SYS-008** Threshold profiles shall be configurable per unit (ICU, step-down,
  general ward) under role-based access control.
- **SYS-009** CareLink nurse-station integration (HL7 ADT/ORM feed) — planned
  for the 1.5.0 release; until then the notifier runs in bench/stub mode.
- **SYS-010** The system shall provide a deterministic simulation mode for
  validation and clinical training, isolated from live patient data.
