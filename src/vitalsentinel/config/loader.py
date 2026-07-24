"""Loads versioned JSON configuration (REQ-003, REQ-005).

Invalid or incomplete configuration must fail safe: the loader raises
ConfigurationError and the application refuses to start rather than run
with partial thresholds.
"""
from __future__ import annotations

import json
from pathlib import Path

from ..exceptions import ConfigurationError
from ..thresholds import VitalThresholds

CONFIGS_DIR = Path(__file__).resolve().parents[3] / "configs"


def load_thresholds(path: str | Path) -> VitalThresholds:
    """Load a threshold profile file into a validated VitalThresholds."""
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ConfigurationError(f"threshold profile not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ConfigurationError(f"threshold profile {path} is not valid JSON: {exc}") from exc

    try:
        return VitalThresholds(
            profile=data["profile"],
            heart_rate_min=float(data["heart_rate"]["min"]),
            heart_rate_max=float(data["heart_rate"]["max"]),
            spo2_min=float(data["spo2"]["min"]),
            systolic_bp_min=float(data["systolic_bp"]["min"]),
            systolic_bp_max=float(data["systolic_bp"]["max"]),
            respiratory_rate_min=float(data["respiratory_rate"]["min"]),
            respiratory_rate_max=float(data["respiratory_rate"]["max"]),
        )
    except KeyError as exc:
        raise ConfigurationError(f"threshold profile {path} missing key {exc}") from exc


def load_profile(name: str = "default_thresholds") -> VitalThresholds:
    """Load a named profile from the repository configs/ directory."""
    return load_thresholds(CONFIGS_DIR / f"{name}.json")


def load_routing(path: str | Path | None = None) -> dict:
    """Load the alert routing table (priority -> list of sink names)."""
    path = Path(path) if path else CONFIGS_DIR / "alert_routing.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ConfigurationError(f"alert routing table not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ConfigurationError(f"alert routing table {path} is not valid JSON: {exc}") from exc
