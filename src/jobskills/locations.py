"""Location helpers for the first Southern California slice."""

from __future__ import annotations

import re

from jobskills.config import SOUTHERN_CALIFORNIA_TERMS

_WHITESPACE = re.compile(r"\s+")


def normalize_location(value: str | None) -> str:
    if value is None:
        return ""
    return _WHITESPACE.sub(" ", str(value)).strip().lower()


def is_southern_california(location: str | None) -> bool:
    """Return True when a posting location looks like San Diego to Los Angeles."""
    text = normalize_location(location)
    if not text:
        return False
    return any(term in text for term in SOUTHERN_CALIFORNIA_TERMS)
