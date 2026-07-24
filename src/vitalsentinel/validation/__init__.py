"""Pre-alert validation gate: plausibility screen and safe-range flags."""
from .range_checks import is_within_safe_range
from .validator import ReadingValidator, ValidationResult

__all__ = ["is_within_safe_range", "ReadingValidator", "ValidationResult"]
