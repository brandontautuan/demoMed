"""Unit tests for threshold profile integrity (REQ-003, REQ-005)."""
import pytest

from vitalsentinel.exceptions import ThresholdError
from vitalsentinel.thresholds import VitalThresholds


class TestProfileIntegrity:
    def test_min_below_max_is_accepted(self, adult_thresholds):
        assert adult_thresholds.heart_rate_max == 120.0

    def test_min_equal_max_is_rejected(self):
        with pytest.raises(ThresholdError):
            VitalThresholds(
                profile="bad",
                heart_rate_min=120.0, heart_rate_max=120.0,
                spo2_min=90.0,
                systolic_bp_min=90.0, systolic_bp_max=180.0,
                respiratory_rate_min=8.0, respiratory_rate_max=30.0,
            )

    def test_inverted_sbp_range_is_rejected(self):
        with pytest.raises(ThresholdError):
            VitalThresholds(
                profile="bad",
                heart_rate_min=40.0, heart_rate_max=120.0,
                spo2_min=90.0,
                systolic_bp_min=200.0, systolic_bp_max=100.0,
                respiratory_rate_min=8.0, respiratory_rate_max=30.0,
            )

    def test_profile_is_immutable(self, adult_thresholds):
        with pytest.raises(AttributeError):
            adult_thresholds.heart_rate_max = 130.0
