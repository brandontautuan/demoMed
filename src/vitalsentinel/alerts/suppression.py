"""Duplicate-alert suppression with per-parameter cooldown (REQ-021)."""
from __future__ import annotations

import logging
from datetime import datetime, timezone

from .alert import Alert

logger = logging.getLogger(__name__)

DEFAULT_COOLDOWN_SECONDS = 300.0  # 5 minutes, per SRS §3.3


class AlertSuppressor:
    """Suppresses repeat alerts for the same (patient, parameter) within a
    cooldown window so the nurse station is not flooded during sustained
    excursions (RISK-006)."""

    def __init__(self, cooldown_seconds: float = DEFAULT_COOLDOWN_SECONDS) -> None:
        self._cooldown = cooldown_seconds
        self._last_dispatch: dict[tuple[str, str], datetime] = {}

    def allow(self, alert: Alert, now: datetime | None = None) -> bool:
        """True if the alert may be dispatched now; records the dispatch."""
        now = now or datetime.now(timezone.utc)
        key = (alert.patient_id, alert.parameter)
        last = self._last_dispatch.get(key)
        if last is not None and (now - last).total_seconds() < self._cooldown:
            logger.debug(
                "suppressed duplicate %s alert for patient=%s (cooldown)",
                alert.parameter, alert.patient_id,
            )
            return False
        self._last_dispatch[key] = now
        return True
