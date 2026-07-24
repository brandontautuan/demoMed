"""Unit tests for safe-range boundary helpers (supports REQ-019/REQ-020)."""
from vitalsentinel.validation import is_within_safe_range


class TestSafeRangeBoundaries:
    def test_midrange_is_safe(self):
        assert is_within_safe_range(80.0, 40.0, 120.0)

    def test_lower_boundary_is_safe(self):
        # REQ-020: lower-limit breach is strictly-below only.
        assert is_within_safe_range(40.0, 40.0, 120.0)

    def test_just_below_upper_is_safe(self):
        assert is_within_safe_range(119.9, 40.0, 120.0)

    def test_upper_boundary_is_not_safe(self):
        """SRS §3.2 / REQ-020: the upper limit itself is a breach.

        Companion case to TC-014. Known red on the 1.4.x line (KI-007) —
        do not silence; see CAPA-2025-014.
        """
        assert not is_within_safe_range(120.0, 40.0, 120.0)

    def test_below_lower_is_not_safe(self):
        assert not is_within_safe_range(39.9, 40.0, 120.0)

    def test_above_upper_is_not_safe(self):
        assert not is_within_safe_range(120.1, 40.0, 120.0)
