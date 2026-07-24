"""VitalSentinel exception hierarchy."""


class VitalSentinelError(Exception):
    """Base class for all VitalSentinel errors."""


class ConfigurationError(VitalSentinelError):
    """Configuration file is unreadable or fails schema checks (REQ-005)."""


class ThresholdError(VitalSentinelError):
    """Threshold profile is internally inconsistent (min >= max, etc.)."""
