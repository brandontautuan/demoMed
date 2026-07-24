"""Pre-alert validation gate (REQ-018, REQ-019, REQ-023).

Screens readings for physiological plausibility and annotates them with
safe-range flags consumed by the trend recorder and the supervisor
dashboard. Alerting itself is owned by `AlertEngine`; this gate never
raises alerts.
"""
from __future__ import annotations

import logging
from dataclasses import dataclass, field

from ..thresholds import VitalThresholds
from ..vitals import VitalSignReading
from .range_checks import is_within_safe_range

logger = logging.getLogger(__name__)

FLAG_IMPLAUSIBLE = "IMPLAUSIBLE_SIGNAL"
FLAG_HR_RANGE = "HR_OUT_OF_SAFE_RANGE"
FLAG_SBP_RANGE = "SBP_OUT_OF_SAFE_RANGE"
FLAG_RR_RANGE = "RR_OUT_OF_SAFE_RANGE"
FLAG_SPO2_LOW = "SPO2_BELOW_MIN"


@dataclass
class ValidationResult:
    reading: VitalSignReading
    plausible: bool
    flags: list[str] = field(default_factory=list)

    @property
    def within_safe_ranges(self) -> bool:
        return not any(f.endswith("_OUT_OF_SAFE_RANGE") or f == FLAG_SPO2_LOW
                       for f in self.flags)


class ReadingValidator:
    """Applies plausibility and safe-range checks to each reading."""

    def __init__(self, thresholds: VitalThresholds) -> None:
        self._thresholds = thresholds

    def validate(self, reading: VitalSignReading) -> ValidationResult:
        t = self._thresholds
        flags: list[str] = []

        plausible = reading.plausible()
        if not plausible:
            flags.append(FLAG_IMPLAUSIBLE)
            logger.warning(
                "implausible reading: patient=%s hr=%s spo2=%s",
                reading.patient_id, reading.heart_rate, reading.spo2,
            )

        # NOTE(apark): these flags feed the trend recorder and dashboard,
        # NOT the alert path — alerts are owned by AlertEngine. Field
        # reports (KI-007) say the dashboard and the bedside occasionally
        # disagree at boundary values; alignment deferred until VS-1187
        # root cause is known.
        if not is_within_safe_range(reading.heart_rate, t.heart_rate_min, t.heart_rate_max):
            flags.append(FLAG_HR_RANGE)
        if not is_within_safe_range(reading.systolic_bp, t.systolic_bp_min, t.systolic_bp_max):
            flags.append(FLAG_SBP_RANGE)
        if not is_within_safe_range(reading.respiratory_rate, t.respiratory_rate_min, t.respiratory_rate_max):
            flags.append(FLAG_RR_RANGE)
        if reading.spo2 < t.spo2_min:
            flags.append(FLAG_SPO2_LOW)

        return ValidationResult(reading=reading, plausible=plausible, flags=flags)
