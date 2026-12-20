"""Location helpers for Southern California and United States slices."""

from __future__ import annotations

import re

from jobskills.config import SOUTHERN_CALIFORNIA_TERMS

_WHITESPACE = re.compile(r"\s+")
_SEGMENT_SPLIT = re.compile(r"\s*[;|]\s*")
_CALIFORNIA = re.compile(r"(?:\bca\b|california)")


def normalize_location(value: str | None) -> str:
    if value is None:
        return ""
    return _WHITESPACE.sub(" ", str(value)).strip().lower()


def _segments(location: str) -> list[str]:
    return [part for part in _SEGMENT_SPLIT.split(location) if part]


def _has_california_context(text: str) -> bool:
    return bool(_CALIFORNIA.search(text))


def _segment_is_southern_california(segment: str) -> bool:
    text = normalize_location(segment)
    if not text:
        return False
    if "southern california" in text or "socal" in text:
        return True
    if not _has_california_context(text):
        return False
    return any(term in text for term in SOUTHERN_CALIFORNIA_TERMS)


def is_southern_california(location: str | None) -> bool:
    """Return True when any listed place is in the first Southern California slice."""
    text = normalize_location(location)
    if not text:
        return False
    return any(_segment_is_southern_california(segment) for segment in _segments(text))


def is_united_states(location: str | None, country_iso: str | None = None) -> bool:
    """Return True when a posting is located in the United States."""
    if country_iso is not None and str(country_iso).strip():
        return str(country_iso).strip().upper() == "US"
    text = normalize_location(location)
    if not text:
        return False
    return bool(
        re.search(r"\busa\b|\bunited states\b|,\s*us\b", text)
        or is_southern_california(location)
    )
