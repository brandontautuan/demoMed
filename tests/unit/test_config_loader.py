"""Unit tests for configuration loading and fail-safe behavior (REQ-005)."""
import pytest

from vitalsentinel.config import load_profile, load_routing, load_thresholds
from vitalsentinel.exceptions import ConfigurationError


class TestThresholdProfiles:
    def test_default_profile_loads(self):
        t = load_profile("default_thresholds")
        assert t.profile == "adult_default"
        assert t.heart_rate_max == 120.0
        assert t.heart_rate_min == 40.0
        assert t.spo2_min == 90.0

    def test_pediatric_profile_loads(self):
        t = load_profile("pediatric_thresholds")
        assert t.heart_rate_max == 160.0

    def test_missing_profile_fails_safe(self, tmp_path):
        with pytest.raises(ConfigurationError):
            load_thresholds(tmp_path / "does_not_exist.json")

    def test_malformed_json_fails_safe(self, tmp_path):
        bad = tmp_path / "bad.json"
        bad.write_text("{ not json", encoding="utf-8")
        with pytest.raises(ConfigurationError):
            load_thresholds(bad)

    def test_missing_key_fails_safe(self, tmp_path):
        incomplete = tmp_path / "incomplete.json"
        incomplete.write_text('{"profile": "x", "heart_rate": {"min": 40, "max": 120}}',
                              encoding="utf-8")
        with pytest.raises(ConfigurationError):
            load_thresholds(incomplete)


class TestRoutingTable:
    def test_routing_loads(self):
        routing = load_routing()
        assert "nurse_station" in routing["high"]
        assert routing["low"] == ["local_log"]
