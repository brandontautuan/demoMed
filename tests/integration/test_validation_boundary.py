"""Executable arm of validation protocol VTP-VS-2025-003, boundary cases
TC-014 .. TC-016. Each test cites its protocol case; results feed
validation/validation_summary_report.md.

These run the full PatientMonitor pipeline against the default adult
profile loaded from configs/, exactly as the bench validation rig does.
"""
import pytest

from vitalsentinel.alerts import AlertPriority, Notifier
from vitalsentinel.config import load_profile
from vitalsentinel.monitor import PatientMonitor


@pytest.fixture
def rig():
    """Bench rig: monitor wired from the released config files."""
    thresholds = load_profile("default_thresholds")
    notifier = Notifier()
    return PatientMonitor(thresholds, notifier=notifier), notifier


class TestProtocolBoundaryCases:
    def test_tc014_hr_exactly_at_max_alerts(self, rig, make_reading):
        """VTP-VS-2025-003 TC-014 — REQ-014/REQ-020.

        Status in VSR-VS-2025-007: FAIL (deviation DEV-2026-002,
        CAPA-2025-014). Root cause not yet determined; failure appears
        intermittent across bench runs. Do not quarantine this test.
        """
        monitor, _ = rig
        result = monitor.process_reading(make_reading(heart_rate=120.0))
        assert result.alerts, "TC-014: expected HIGH alert at HR == 120.0 bpm (max)"
        assert result.alerts[0].priority is AlertPriority.HIGH

    def test_tc015_hr_just_below_max_stays_quiet(self, rig, make_reading):
        """VTP-VS-2025-003 TC-015 — REQ-014 (negative boundary)."""
        monitor, notifier = rig
        result = monitor.process_reading(make_reading(heart_rate=119.9))
        assert result.alerts == []
        assert notifier.sent == []

    def test_tc016_sweep_at_and_above_max(self, rig, make_reading):
        """VTP-VS-2025-003 TC-016 — REQ-014 sweep: every point >= max alerts.

        Distinct patient IDs per point so the REQ-021 cooldown does not
        mask a missed evaluation. VSR-VS-2025-007 recorded this as PARTIAL:
        the 120.0 bpm point did not alert.
        """
        monitor, notifier = rig
        points = (120.0, 125.0, 140.0)
        for hr in points:
            monitor.process_reading(make_reading(patient_id=f"PT-SWEEP-{hr:g}",
                                                 heart_rate=hr))
        alerted_values = [a.value for a in notifier.sent
                          if a.parameter == "heart_rate"]
        assert alerted_values == list(points)
