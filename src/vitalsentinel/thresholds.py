"""Configured safety threshold profiles (REQ-003, REQ-022).

Boundary semantics are normative and defined by REQ-020 (SRS §3.2):
a reading exactly AT a configured upper limit is a breach and must alert;
for lower limits, only values strictly below the limit breach. The
comparison operators that implement this live in
`vitalsentinel.alerts.engine` and `vitalsentinel.validation.range_checks`
(software item VS-SW-114) — do not change them without design-control
review. See design/alert_engine_design.md and DHF-2024-018.
"""
from __future__ import annotations

from dataclasses import dataclass

from .exceptions import ThresholdError


@dataclass(frozen=True)
class VitalThresholds:
    """Safety thresholds for one patient population profile."""

    profile: str
    heart_rate_min: float       # bpm
    heart_rate_max: float       # bpm
    spo2_min: float             # %
    systolic_bp_min: float      # mmHg
    systolic_bp_max: float      # mmHg
    respiratory_rate_min: float  # breaths/min
    respiratory_rate_max: float  # breaths/min

    def __post_init__(self) -> None:
        pairs = (
            ("heart_rate", self.heart_rate_min, self.heart_rate_max),
            ("systolic_bp", self.systolic_bp_min, self.systolic_bp_max),
            ("respiratory_rate", self.respiratory_rate_min, self.respiratory_rate_max),
        )
        for name, low, high in pairs:
            if low >= high:
                raise ThresholdError(
                    f"profile {self.profile!r}: {name}_min ({low}) must be < "
                    f"{name}_max ({high})"
                )
        if not 0 < self.spo2_min <= 100:
            raise ThresholdError(
                f"profile {self.profile!r}: spo2_min ({self.spo2_min}) out of range"
            )
