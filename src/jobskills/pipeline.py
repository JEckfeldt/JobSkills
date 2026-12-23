"""Build the eligible CS job dataset, skill groups, pandas rankings, and SQL rankings."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from jobskills.config import (
    DATA_PROCESSED_DIR,
    DEFAULT_BUILD_REGION,
    ELIGIBLE_JOBS_FILENAME,
    ELIGIBLE_JOBS_US_FILENAME,
    HARD_SKILL_RANKINGS_FILENAME,
    HARD_SKILL_RANKINGS_US_FILENAME,
    SKILL_GROUPS_FILENAME,
    SKILL_GROUPS_US_FILENAME,
    SOFT_SKILL_RANKINGS_FILENAME,
    SOFT_SKILL_RANKINGS_US_FILENAME,
)
from jobskills.eligibility import eligibility_reason
from jobskills.extract import (
    extract_degrees,
    extract_min_years,
    extract_skills,
    extract_soft_skills,
    looks_entry_level,
    skills_to_text,
)
from jobskills.filter_postings import normalize_region, region_slice_path
from jobskills.group import assign_skill_groups, skill_group_summary, skill_rankings
from jobskills.roles import is_cs_tech_role
from jobskills.sql_rankings import SqlRankingResult, write_sql_rankings


def eligible_jobs_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = ELIGIBLE_JOBS_FILENAME if region == "socal" else ELIGIBLE_JOBS_US_FILENAME
    return DATA_PROCESSED_DIR / filename


def skill_groups_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = SKILL_GROUPS_FILENAME if region == "socal" else SKILL_GROUPS_US_FILENAME
    return DATA_PROCESSED_DIR / filename


def hard_skill_rankings_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = HARD_SKILL_RANKINGS_FILENAME if region == "socal" else HARD_SKILL_RANKINGS_US_FILENAME
    return DATA_PROCESSED_DIR / filename


def soft_skill_rankings_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = SOFT_SKILL_RANKINGS_FILENAME if region == "socal" else SOFT_SKILL_RANKINGS_US_FILENAME
    return DATA_PROCESSED_DIR / filename


@dataclass(frozen=True)
class EligibleBuildResult:
    """Files and tables produced by one eligible-job build."""

    jobs_path: Path
    groups_path: Path
    hard_rankings_path: Path
    soft_rankings_path: Path
    eligible: pd.DataFrame
    summary: pd.DataFrame
    hard_rankings: pd.DataFrame
    soft_rankings: pd.DataFrame
    sql_rankings: SqlRankingResult


def annotate_postings(df: pd.DataFrame) -> pd.DataFrame:
    """Add extracted requirements, skills, and eligibility fields to postings."""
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
    annotated["soft_skills"] = annotated["description"].map(
        lambda text: skills_to_text(extract_soft_skills(text))
    )
    annotated["eligibility_reason"] = [
        eligibility_reason(title, description)
        for title, description in zip(annotated["title"], annotated["description"], strict=False)
    ]
    return annotated


def build_eligible_dataset(
    source: Path | None = None,
    region: str = DEFAULT_BUILD_REGION,
) -> EligibleBuildResult:
    """Keep eligible CS jobs for one region and write groups plus rankings."""
    region = normalize_region(region)
    input_path = source or region_slice_path(region)
    if not input_path.exists():
        raise FileNotFoundError(
            f"Missing {input_path}. Run `python -m jobskills filter-2026 --region {region}` first."
        )

    DATA_PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    postings = pd.read_parquet(input_path)
    # Check CS titles first so the US pass does not extract every non-tech row.
    cs_postings = postings[postings["title"].map(is_cs_tech_role)].copy()
    annotated = annotate_postings(cs_postings)
    eligible = annotated[annotated["eligibility_reason"].notna()].copy()
    eligible = assign_skill_groups(eligible)
    summary = skill_group_summary(eligible)
    hard_rankings = skill_rankings(eligible, "skills")
    soft_rankings = skill_rankings(eligible, "soft_skills")

    jobs_path = eligible_jobs_path(region)
    groups_path = skill_groups_path(region)
    hard_path = hard_skill_rankings_path(region)
    soft_path = soft_skill_rankings_path(region)
    eligible.to_parquet(jobs_path, index=False)
    summary.to_csv(groups_path, index=False)
    hard_rankings.to_csv(hard_path, index=False)
    soft_rankings.to_csv(soft_path, index=False)
    sql_rankings = write_sql_rankings(eligible, region=region)
    return EligibleBuildResult(
        jobs_path=jobs_path,
        groups_path=groups_path,
        hard_rankings_path=hard_path,
        soft_rankings_path=soft_path,
        eligible=eligible,
        summary=summary,
        hard_rankings=hard_rankings,
        soft_rankings=soft_rankings,
        sql_rankings=sql_rankings,
    )
