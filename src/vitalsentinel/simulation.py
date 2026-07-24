"""Deterministic vitals generator for bench testing and CI.

NOT part of the released device software — used by the sim lab, the
integration suite, and the automated arm of the validation protocol.
"""
from __future__ import annotations

import random

from .vitals import VitalSignReading


class VitalsSimulator:
    """Generates repeatable VitalSignReading sequences from a fixed seed."""

    def __init__(self, seed: int = 20250401) -> None:
        self._rng = random.Random(seed)

    def normal_reading(self, patient_id: str = "SIM-001") -> VitalSignReading:
        r = self._rng
        return VitalSignReading(
            patient_id=patient_id,
            heart_rate=r.uniform(60, 95),
            spo2=r.uniform(95, 100),
            systolic_bp=r.uniform(105, 130),
            diastolic_bp=r.uniform(65, 85),
            respiratory_rate=r.uniform(12, 18),
        )

    def tachycardic(self, patient_id: str = "SIM-001", rate: float = 150.0) -> VitalSignReading:
        return VitalSignReading(
            patient_id=patient_id,
            heart_rate=rate,
            spo2=96.0,
            systolic_bp=128.0,
            diastolic_bp=82.0,
            respiratory_rate=17.0,
        )

    def at_hr_limit(self, patient_id: str = "SIM-001", limit: float = 120.0) -> VitalSignReading:
        """Reading pinned EXACTLY at the configured HR max.

        Added for the VS-1187 repro attempts (bench note BN-2025-083).
        Field units show *intermittent* behavior at the limit — sometimes
        the alert fires, sometimes not — while this generator is
        deterministic, so the sim has never reproduced the field pattern.
        Working theory remains a sampling/timing race at the gateway; the
        120.0 bpm point in the TC-016 sweep is the closest lab analogue.
        """
        return VitalSignReading(
            patient_id=patient_id,
            heart_rate=limit,
            spo2=97.0,
            systolic_bp=118.0,
            diastolic_bp=76.0,
            respiratory_rate=15.0,
        )
