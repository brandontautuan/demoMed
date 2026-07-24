"""Domain model for patient vital sign readings.

Readings arrive from the bedside gateway feed (SYS-002) at ~1 Hz and are
treated as immutable value objects throughout the pipeline.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum


class SignalQuality(Enum):
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"


@dataclass(frozen=True)
class VitalSignReading:
    """One sampled vital-signs frame for a single patient."""

    patient_id: str
    heart_rate: float          # beats per minute
    spo2: float                # peripheral oxygen saturation, %
    systolic_bp: float         # mmHg
    diastolic_bp: float        # mmHg
    respiratory_rate: float    # breaths per minute
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    signal_quality: SignalQuality = SignalQuality.GOOD
    source_device: str = "bedside_gateway"

    def plausible(self) -> bool:
        """Gross physiological plausibility screen (REQ-018).

        This is NOT the safety threshold check — it only filters artifacts
        such as lead-off zeros and sensor rail values before they reach the
        alert engine (REQ-023).
        """
        return (
            0 < self.heart_rate <= 300
            and 50 <= self.spo2 <= 100
            and 40 <= self.systolic_bp <= 300
            and 20 <= self.diastolic_bp <= 200
            and 2 <= self.respiratory_rate <= 80
        )
