"""Unit tests for the pre-alert validation gate (REQ-018, REQ-019, REQ-023)."""
import pytest

from vitalsentinel.validation import ReadingValidator
from vitalsentinel.validation.validator import (
    FLAG_HR_RANGE,
    FLAG_IMPLAUSIBLE,
    FLAG_SPO2_LOW,
)


@pytest.fixture
def validator(adult_thresholds):
    return ReadingValidator(adult_thresholds)


class TestPlausibility:
    def test_clean_reading_is_acceptable(self, validator, make_reading):
        result = validator.validate(make_reading())
        assert result.plausible
        assert result.flags == []
        assert result.within_safe_ranges

    def test_leadoff_zero_is_implausible(self, validator, make_reading):
        result = validator.validate(make_reading(heart_rate=0.0))
        assert not result.plausible
        assert FLAG_IMPLAUSIBLE in result.flags

    def test_sensor_rail_is_implausible(self, validator, make_reading):
        result = validator.validate(make_reading(heart_rate=999.0))
        assert not result.plausible


class TestSafeRangeFlags:
    def test_high_hr_is_flagged(self, validator, make_reading):
        result = validator.validate(make_reading(heart_rate=150.0))
        assert FLAG_HR_RANGE in result.flags
        assert not result.within_safe_ranges

    def test_hr_at_max_is_flagged(self, validator, make_reading):
        """REQ-019 + REQ-020: HR exactly at the max is outside the safe
        range and must be flagged for the supervisor dashboard.

        Red on the 1.4.x line — same investigation as KI-007 / VS-1187.
        Dashboard vs bedside disagreement at boundary values was the first
        symptom reported by the field.
        """
        result = validator.validate(make_reading(heart_rate=120.0))
        assert FLAG_HR_RANGE in result.flags

    def test_low_spo2_is_flagged(self, validator, make_reading):
        result = validator.validate(make_reading(spo2=85.0))
        assert FLAG_SPO2_LOW in result.flags

    def test_hr_just_below_max_is_not_flagged(self, validator, make_reading):
        result = validator.validate(make_reading(heart_rate=119.9))
        assert FLAG_HR_RANGE not in result.flags
