"""Keep CS jobs that match the candidate's degrees and experience."""

from __future__ import annotations

from jobskills.config import CANDIDATE_MAX_BACHELOR_YEARS, CANDIDATE_MAX_MASTER_YEARS
from jobskills.extract import (
    extract_degrees,
    extract_min_years,
    is_senior_title,
    looks_entry_level,
)
from jobskills.roles import is_cs_tech_role


def eligibility_reason(title: str | None, description: str | None) -> str | None:
    """Return why a posting fits, or None when it should be dropped."""
    if not is_cs_tech_role(title):
        return None
    if is_senior_title(title):
        return None

    text = description or ""
    years = extract_min_years(text)
    degrees = extract_degrees(text)
    entry = looks_entry_level(title, text)

    if degrees["phd"] and not degrees["bachelor"] and not degrees["master"]:
        return None
    if years is not None and years > CANDIDATE_MAX_BACHELOR_YEARS:
        return None

    if degrees["master"] and not degrees["bachelor"]:
        if years is None:
            return "master_entry" if entry else None
        if years <= CANDIDATE_MAX_MASTER_YEARS:
            return "master_no_experience"
        return None

    if years is not None and years <= CANDIDATE_MAX_BACHELOR_YEARS:
        if degrees["bachelor"] or degrees["master"]:
            return "degree_and_low_experience"
        return "low_experience"

    if years is None and not degrees["bachelor"] and not degrees["master"]:
        return "entry_level_unknown_requirements" if entry else None

    if years is None and (degrees["bachelor"] or degrees["master"]):
        return "degree_entry_level" if entry else None

    return None


def is_eligible_job(title: str | None, description: str | None) -> bool:
    return eligibility_reason(title, description) is not None
