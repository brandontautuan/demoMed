"""VitalSentinel core monitoring library.

Meridian Biosignals, Inc. — Software as a Medical Device (SaMD) component.
Software item VS-SW-100, IEC 62304 Class B.
"""
from .version import __version__
from .vitals import SignalQuality, VitalSignReading
from .thresholds import VitalThresholds
from .alerts import Alert, AlertEngine, AlertPriority, AlertStatus, AlertSuppressor, Notifier
from .validation import ReadingValidator, ValidationResult, is_within_safe_range
from .monitor import MonitorResult, PatientMonitor

__all__ = [
    "__version__",
    "SignalQuality",
    "VitalSignReading",
    "VitalThresholds",
    "Alert",
    "AlertEngine",
    "AlertPriority",
    "AlertStatus",
    "AlertSuppressor",
    "Notifier",
    "ReadingValidator",
    "ValidationResult",
    "is_within_safe_range",
    "MonitorResult",
    "PatientMonitor",
]
