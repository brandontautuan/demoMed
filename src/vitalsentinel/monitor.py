"""Top-level per-reading monitoring pipeline.

Orchestration (see design/software_architecture.md §4):

    gateway feed -> ReadingValidator -> AlertEngine -> AlertSuppressor
                 -> Notifier -> (nurse station / pager / audit log)
"""
from __future__ import annotations

import logging
from dataclasses import dataclass, field

from .alerts import Alert, AlertEngine, AlertSuppressor, Notifier
from .thresholds import VitalThresholds
from .validation import ReadingValidator, ValidationResult
from .vitals import VitalSignReading

logger = logging.getLogger(__name__)


@dataclass
class MonitorResult:
    """Outcome of processing one reading through the pipeline."""

    reading: VitalSignReading
    validation: ValidationResult
    alerts: list[Alert] = field(default_factory=list)
    dispatched: list[Alert] = field(default_factory=list)


class PatientMonitor:
    """Coordinates validation, alerting, suppression, and dispatch."""

    def __init__(
        self,
        thresholds: VitalThresholds,
        notifier: Notifier | None = None,
        suppressor: AlertSuppressor | None = None,
    ) -> None:
        self._engine = AlertEngine(thresholds)
        self._validator = ReadingValidator(thresholds)
        self._notifier = notifier or Notifier()
        self._suppressor = suppressor or AlertSuppressor()

    @property
    def engine(self) -> AlertEngine:
        return self._engine

    def process_reading(self, reading: VitalSignReading) -> MonitorResult:
        validation = self._validator.validate(reading)

        # REQ-023: implausible readings never reach the alert engine.
        if not validation.plausible:
            logger.warning(
                "dropping implausible reading: patient=%s", reading.patient_id
            )
            return MonitorResult(reading=reading, validation=validation)

        alerts = self._engine.evaluate(reading)
        dispatched: list[Alert] = []
        for alert in alerts:
            if self._suppressor.allow(alert):
                self._notifier.dispatch(alert)
                dispatched.append(alert)

        return MonitorResult(
            reading=reading,
            validation=validation,
            alerts=alerts,
            dispatched=dispatched,
        )
