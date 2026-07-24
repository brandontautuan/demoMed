"""Alert dispatch to downstream notification sinks.

Bench-top implementation: until the CareLink nurse-station integration
(SYS-009) lands, dispatched alerts are recorded in memory and written to
the audit log. Integration tests assert against `Notifier.sent`.
"""
from __future__ import annotations

import logging

from .alert import Alert

logger = logging.getLogger(__name__)


class Notifier:
    """Routes alerts to sinks named by the routing table (REQ-013)."""

    def __init__(self, routing: dict | None = None) -> None:
        self._routing = routing or {}
        self.sent: list[Alert] = []

    def dispatch(self, alert: Alert) -> None:
        # Fallback to local_log when the routing table omits a priority
        # (fixed in 1.3.0 — LOW alerts were silently dropped before).
        route = self._routing.get(alert.priority.value, ["local_log"])
        self.sent.append(alert)
        logger.info(
            "dispatched alert %s patient=%s via %s",
            alert.alert_id, alert.patient_id, ",".join(route),
        )
