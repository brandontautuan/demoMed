"""Centralized logging configuration supporting the audit trail (REQ-004)."""
from __future__ import annotations

import logging
import sys
import time

AUDIT_FORMAT = "%(asctime)sZ | %(levelname)-7s | %(name)s | %(message)s"


def configure_logging(level: int = logging.INFO) -> None:
    """Attach a UTC audit formatter to the 'vitalsentinel' logger tree."""
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(AUDIT_FORMAT, datefmt="%Y-%m-%dT%H:%M:%S")
    formatter.converter = time.gmtime
    handler.setFormatter(formatter)

    root = logging.getLogger("vitalsentinel")
    root.setLevel(level)
    if not root.handlers:
        root.addHandler(handler)
    root.propagate = False
