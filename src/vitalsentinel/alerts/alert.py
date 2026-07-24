"""Alert value object and priority model (REQ-012, REQ-013)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum


class AlertPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class AlertStatus(Enum):
    ACTIVE = "active"
    ACKNOWLEDGED = "acknowledged"
    CLEARED = "cleared"


@dataclass
class Alert:
    """A single raised alert. Identity is `alert_id`; content per REQ-012."""

    alert_id: str
    patient_id: str
    parameter: str            # e.g. "heart_rate", "spo2"
    value: float              # measured value that breached
    threshold: float          # configured limit that was breached
    priority: AlertPriority
    message: str
    raised_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    status: AlertStatus = AlertStatus.ACTIVE
