"""Unit tests for AlertEngine threshold evaluation.

Maps to validation protocol cases TC-010 .. TC-016
(validation/validation_protocol.md) and requirements REQ-014 .. REQ-017.
"""
import pytest

from vitalsentinel.alerts import AlertEngine, AlertPriority


@pytest.fixture
def engine(adult_thresholds):
    return AlertEngine(adult_thresholds)


class TestHeartRate:
    def test_normal_hr_produces_no_alert(self, engine, make_reading):
        assert engine.evaluate(make_reading(heart_rate=72.0)) == []

    def test_hr_well_above_max_raises_high_alert(self, engine, make_reading):
        """TC-010 / REQ-014."""
        alerts = engine.evaluate(make_reading(heart_rate=148.0))
        assert len(alerts) == 1
        assert alerts[0].parameter == "heart_rate"
        assert alerts[0].priority is AlertPriority.HIGH

    def test_hr_below_min_raises_high_alert(self, engine, make_reading):
        """TC-011 / REQ-015."""
        alerts = engine.evaluate(make_reading(heart_rate=33.0))
        assert len(alerts) == 1
        assert alerts[0].priority is AlertPriority.HIGH

    def test_hr_just_below_max_is_safe(self, engine, make_reading):
        """TC-015: 119.9 bpm with max=120 must stay quiet."""
        assert engine.evaluate(make_reading(heart_rate=119.9)) == []

    def test_hr_at_min_produces_no_alert(self, engine, make_reading):
        # REQ-015: only values strictly below the min breach.
        assert engine.evaluate(make_reading(heart_rate=40.0)) == []

    def test_hr_exactly_at_max_raises_high_alert(self, engine, make_reading):
        """REQ-014 / REQ-020 / TC-014: a value AT the configured max breaches.

        SRS §3.2: 'greater than or equal to'. This case has been failing
        intermittently in CI since the 1.4.1 cycle — tracked as KI-007 /
        VS-1187. QA decision (tokafor, 2025-12-02): do NOT mark xfail; the
        failure stays visible until CAPA-2025-014 closes.
        """
        alerts = engine.evaluate(make_reading(heart_rate=120.0))
        assert len(alerts) == 1
        assert alerts[0].priority is AlertPriority.HIGH

    @pytest.mark.parametrize("hr", [120.0, 124.0, 131.5, 160.0])
    def test_tachy_sweep_at_and_above_max_alerts(self, engine, make_reading, hr):
        """TC-016 sweep: every value >= heart_rate_max must alert (REQ-014)."""
        alerts = engine.evaluate(make_reading(heart_rate=hr))
        assert alerts, f"expected HIGH alert at HR={hr} (>= max per REQ-020)"


class TestOtherParameters:
    def test_spo2_below_min_raises_critical(self, engine, make_reading):
        """TC-012 / REQ-016."""
        alerts = engine.evaluate(make_reading(spo2=87.0))
        assert len(alerts) == 1
        assert alerts[0].priority is AlertPriority.CRITICAL

    def test_spo2_at_min_produces_no_alert(self, engine, make_reading):
        assert engine.evaluate(make_reading(spo2=90.0)) == []

    def test_sbp_above_max_raises_medium(self, engine, make_reading):
        """TC-013 / REQ-017."""
        alerts = engine.evaluate(make_reading(systolic_bp=195.0))
        assert len(alerts) == 1
        assert alerts[0].priority is AlertPriority.MEDIUM

    def test_rr_above_max_raises_medium(self, engine, make_reading):
        alerts = engine.evaluate(make_reading(respiratory_rate=36.0))
        assert len(alerts) == 1
        assert alerts[0].priority is AlertPriority.MEDIUM

    def test_clean_reading_produces_no_alerts(self, engine, make_reading):
        assert engine.evaluate(make_reading()) == []


class TestCharacterizationLocks:
    def test_boundary_120_behavior_lock(self, engine, make_reading):
        """CHARACTERIZATION LOCK — temporary, added 2025-11-14 (mrodriguez).

        Pins CURRENT behavior at HR == heart_rate_max so that no refactor
        can silently change it in either direction while VS-1187 is open.
        This intentionally contradicts
        test_hr_exactly_at_max_raises_high_alert: exactly ONE of the two is
        to be updated (not deleted) once CAPA-2025-014 determines root
        cause. If you are reading this because the lock just went red —
        good, that means the behavior moved; go talk to QA before merging.
        """
        assert engine.evaluate(make_reading(heart_rate=120.0)) == []
