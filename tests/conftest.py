"""Shared pytest fixtures.

The src/ path shim lets the suite run from a bare checkout without an
editable install (packaging CI is still on the backlog — VS-0977).
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from vitalsentinel.thresholds import VitalThresholds  # noqa: E402
from vitalsentinel.vitals import VitalSignReading  # noqa: E402


@pytest.fixture
def adult_thresholds() -> VitalThresholds:
    """Default adult profile; mirrors configs/default_thresholds.json."""
    return VitalThresholds(
        profile="adult_default",
        heart_rate_min=40.0,
        heart_rate_max=120.0,
        spo2_min=90.0,
        systolic_bp_min=90.0,
        systolic_bp_max=180.0,
        respiratory_rate_min=8.0,
        respiratory_rate_max=30.0,
    )


@pytest.fixture
def make_reading():
    """Factory for VitalSignReading with healthy defaults; override per test."""
    def _make(patient_id: str = "PT-1001", **overrides) -> VitalSignReading:
        values = dict(
            patient_id=patient_id,
            heart_rate=72.0,
            spo2=98.0,
            systolic_bp=122.0,
            diastolic_bp=78.0,
            respiratory_rate=14.0,
        )
        values.update(overrides)
        return VitalSignReading(**values)
    return _make
