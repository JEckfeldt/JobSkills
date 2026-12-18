"""Build the eligible CS job dataset and skill groups."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from jobskills.config import (
    DATA_PROCESSED_DIR,
    ELIGIBLE_JOBS_FILENAME,
    SKILL_GROUPS_FILENAME,
)
from jobskills.eligibility import eligibility_reason
from jobskills.extract import (
    extract_degrees,
    extract_min_years,
    extract_skills,
    looks_entry_level,
    skills_to_text,
)
from jobskills.filter_postings import socal_2026_path
from jobskills.group import assign_skill_groups, skill_group_summary
from jobskills.roles import is_cs_tech_role


def eligible_jobs_path() -> Path:
    return DATA_PROCESSED_DIR / ELIGIBLE_JOBS_FILENAME


def skill_groups_path() -> Path:
    return DATA_PROCESSED_DIR / SKILL_GROUPS_FILENAME


def annotate_postings(df: pd.DataFrame) -> pd.DataFrame:
    annotated = df.copy()
    annotated["is_cs_tech"] = annotated["title"].map(is_cs_tech_role)
    annotated["min_years"] = annotated["description"].map(extract_min_years)
    degrees = annotated["description"].map(extract_degrees)
    annotated["requires_bachelor"] = degrees.map(lambda value: value["bachelor"])
    annotated["requires_master"] = degrees.map(lambda value: value["master"])
    annotated["requires_phd"] = degrees.map(lambda value: value["phd"])
    annotated["entry_level_signal"] = [
        looks_entry_level(title, description)
        for title, description in zip(annotated["title"], annotated["description"], strict=False)
    ]
    annotated["skills"] = annotated["description"].map(lambda text: skills_to_text(extract_skills(text)))
    annotated["eligibility_reason"] = [
        eligibility_reason(title, description)
        for title, description in zip(annotated["title"], annotated["description"], strict=False)
    ]
    return annotated


def build_eligible_dataset(source: Path | None = None) -> tuple[Path, Path, pd.DataFrame, pd.DataFrame]:
    input_path = source or socal_2026_path()
    if not input_path.exists():
        raise FileNotFoundError(
            f"Missing {input_path}. Run `python -m jobskills filter-socal-2026` first."
        )

    DATA_PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    annotated = annotate_postings(pd.read_parquet(input_path))
    eligible = annotated[annotated["eligibility_reason"].notna()].copy()
    eligible = assign_skill_groups(eligible)
    summary = skill_group_summary(eligible)

    jobs_path = eligible_jobs_path()
    groups_path = skill_groups_path()
    eligible.to_parquet(jobs_path, index=False)
    summary.to_csv(groups_path, index=False)
    return jobs_path, groups_path, eligible, summary
