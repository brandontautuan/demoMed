"""End-to-end pipeline tests: validate -> evaluate -> suppress -> dispatch.

Maps to validation/protocol cases TC-014, TC-017 and SYS-level flow SYS-004.
"""
import pytest

from vitalsentinel.alerts import AlertPriority, Notifier
from vitalsentinel.monitor import PatientMonitor


@pytest.fixture
def monitor_and_notifier(adult_thresholds):
    notifier = Notifier()
    return PatientMonitor(adult_thresholds, notifier=notifier), notifier


class TestEndToEndAlerting:
    def test_tachy_reading_dispatches_high_alert(self, monitor_and_notifier, make_reading):
        monitor, notifier = monitor_and_notifier
        result = monitor.process_reading(make_reading(heart_rate=160.0))
        assert len(notifier.sent) == 1
        assert result.dispatched[0].priority is AlertPriority.HIGH

    def test_boundary_hr_reading_dispatches_high_alert(self, monitor_and_notifier, make_reading):
        """TC-014 end-to-end: reading pinned at exactly 120.0 bpm (the
        configured max) must raise and dispatch a HIGH alert (REQ-014/020).

        Currently failing on the 1.4.x line — tracked as KI-007 / VS-1187 /
        CAPA-2025-014. Sim-lab repro attempts with VitalsSimulator were
        inconclusive (bench note BN-2025-083); QA suspects the gateway
        feed. Keep this test visible — do not xfail.
        """
        monitor, _ = monitor_and_notifier
        result = monitor.process_reading(make_reading(heart_rate=120.0))
        assert result.dispatched, (
            "expected HIGH alert at HR == configured max per REQ-014/REQ-020"
        )
        assert result.dispatched[0].priority is AlertPriority.HIGH

    def test_normal_reading_stays_quiet(self, monitor_and_notifier, make_reading):
        monitor, notifier = monitor_and_notifier
        result = monitor.process_reading(make_reading())
        assert result.alerts == []
        assert notifier.sent == []

    def test_implausible_reading_never_reaches_engine(self, monitor_and_notifier, make_reading):
        """REQ-023: lead-off artifact (HR=0) is dropped before alerting."""
        monitor, notifier = monitor_and_notifier
        result = monitor.process_reading(make_reading(heart_rate=0.0))
        assert result.alerts == []
        assert notifier.sent == []

    def test_sustained_tachy_dispatches_once_per_cooldown(self, monitor_and_notifier, make_reading):
        """TC-017 / REQ-021."""
        monitor, notifier = monitor_and_notifier
        for _ in range(3):
            monitor.process_reading(make_reading(heart_rate=160.0))
        assert len(notifier.sent) == 1

    def test_spo2_desat_dispatches_critical(self, monitor_and_notifier, make_reading):
        monitor, notifier = monitor_and_notifier
        monitor.process_reading(make_reading(spo2=84.0))
        assert notifier.sent[0].priority is AlertPriority.CRITICAL
