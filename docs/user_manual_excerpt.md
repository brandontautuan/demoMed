# VitalSentinel™ Clinical User Manual — Excerpt

Doc ID: VS-UM-001 · Rev: B · Section 6.2 "Threshold Alerts"

> **6.2.1 Heart rate limits.** VitalSentinel generates a HIGH-priority
> tachycardia alert when the measured heart rate **reaches or exceeds** the
> configured maximum heart rate limit (factory default: 120 bpm for the
> adult profile). A HIGH-priority bradycardia alert is generated when the
> measured heart rate falls **below** the configured minimum limit
> (factory default: 40 bpm).
>
> **6.2.2 Alert annunciation.** HIGH- and CRITICAL-priority alerts are
> annunciated at the bedside unit and routed to the nurse station and the
> on-call pager according to the configured routing table.
>
> **6.2.3 Repeat alerts.** During a sustained excursion, repeat alerts for
> the same parameter are suppressed for 5 minutes to reduce alarm fatigue.
> The underlying trend remains visible on the supervisor dashboard.

*Documentation note (rev B, 2024-06): wording "reaches or exceeds" adopted
per the inclusive-boundary design decision — see DHF-2024-018 and REQ-020.
This wording is normative for labeling; flag any software behavior that
disagrees with it to Quality immediately.*
