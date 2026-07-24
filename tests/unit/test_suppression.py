"""Unit tests for duplicate-alert suppression (REQ-021, RISK-006)."""
from datetime import datetime, timedelta, timezone

from vitalsentinel.alerts import Alert, AlertPriority, AlertSuppressor

T0 = datetime(2026, 1, 15, 12, 0, 0, tzinfo=timezone.utc)


def make_alert(patient_id="PT-1001", parameter="heart_rate") -> Alert:
    return Alert(
        alert_id="TEST-01",
        patient_id=patient_id,
        parameter=parameter,
        value=150.0,
        threshold=120.0,
        priority=AlertPriority.HIGH,
        message="test alert",
    )


class TestCooldown:
    def test_first_alert_is_allowed(self):
        assert AlertSuppressor().allow(make_alert(), now=T0)

    def test_duplicate_within_cooldown_is_suppressed(self):
        s = AlertSuppressor(cooldown_seconds=300.0)
        assert s.allow(make_alert(), now=T0)
        assert not s.allow(make_alert(), now=T0 + timedelta(seconds=60))

    def test_alert_after_cooldown_is_allowed(self):
        s = AlertSuppressor(cooldown_seconds=300.0)
        assert s.allow(make_alert(), now=T0)
        assert s.allow(make_alert(), now=T0 + timedelta(seconds=301))

    def test_different_parameter_is_not_suppressed(self):
        s = AlertSuppressor(cooldown_seconds=300.0)
        assert s.allow(make_alert(parameter="heart_rate"), now=T0)
        assert s.allow(make_alert(parameter="spo2"), now=T0 + timedelta(seconds=10))

    def test_different_patient_is_not_suppressed(self):
        s = AlertSuppressor(cooldown_seconds=300.0)
        assert s.allow(make_alert(patient_id="PT-1001"), now=T0)
        assert s.allow(make_alert(patient_id="PT-1002"), now=T0 + timedelta(seconds=10))
