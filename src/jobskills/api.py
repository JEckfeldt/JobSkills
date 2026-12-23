"""Read-only API for skill rankings and eligible jobs."""

from __future__ import annotations

from typing import Any

import pandas as pd
from fastapi import FastAPI, HTTPException, Query

from jobskills.filter_postings import normalize_region
from jobskills.pipeline import eligible_jobs_path
from jobskills.sql_rankings import (
    sql_hard_skill_rankings_path,
    sql_soft_skill_rankings_path,
    sql_tool_rankings_path,
)

app = FastAPI(
    title="JobSkills API",
    description="Read-only rankings and eligible CS jobs from the local Built In pipeline.",
    version="0.1.0",
)

JOB_COLUMNS = [
    "global_id",
    "title",
    "company",
    "location",
    "min_years",
    "skills",
    "soft_skills",
    "eligibility_reason",
    "unified_title",
]
DEFAULT_API_REGION = "us"
MAX_JOB_LIMIT = 100


def _missing_data(region: str, path_name: str) -> HTTPException:
    return HTTPException(
        status_code=404,
        detail=(
            f"Missing {path_name} for region '{region}'. "
            f"Run `python -m jobskills build-eligible --region {region}` first."
        ),
    )


def _read_rankings(path, region: str) -> list[dict[str, Any]]:
    if not path.exists():
        raise _missing_data(region, path.name)
    rankings = pd.read_csv(path)
    return rankings.to_dict(orient="records")


def _skill_tokens(value: object) -> set[str]:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return set()
    return {part.strip().lower() for part in str(value).split("|") if part.strip()}


def _job_records(df: pd.DataFrame) -> list[dict[str, Any]]:
    available = [column for column in JOB_COLUMNS if column in df.columns]
    records = df[available].copy()
    records = records.where(pd.notna(records), None)
    return records.to_dict(orient="records")


def _region_or_400(region: str) -> str:
    try:
        return normalize_region(region)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/health")
def health() -> dict[str, Any]:
    """Report whether the local ranking and job files are present."""
    regions = {}
    for region in ("socal", "us"):
        regions[region] = {
            "jobs": eligible_jobs_path(region).exists(),
            "hard_skills": sql_hard_skill_rankings_path(region).exists(),
            "tools": sql_tool_rankings_path(region).exists(),
            "soft_skills": sql_soft_skill_rankings_path(region).exists(),
        }
    return {"status": "ok", "regions": regions}


@app.get("/rankings/hard-skills")
def hard_skill_rankings(region: str = Query(DEFAULT_API_REGION)) -> dict[str, Any]:
    region = _region_or_400(region)
    rankings = _read_rankings(sql_hard_skill_rankings_path(region), region)
    return {"region": region, "rankings": rankings}


@app.get("/rankings/tools")
def tool_rankings(region: str = Query(DEFAULT_API_REGION)) -> dict[str, Any]:
    region = _region_or_400(region)
    rankings = _read_rankings(sql_tool_rankings_path(region), region)
    return {"region": region, "rankings": rankings}


@app.get("/rankings/soft-skills")
def soft_skill_rankings(region: str = Query(DEFAULT_API_REGION)) -> dict[str, Any]:
    region = _region_or_400(region)
    rankings = _read_rankings(sql_soft_skill_rankings_path(region), region)
    return {"region": region, "rankings": rankings}


@app.get("/jobs")
def jobs(
    region: str = Query(DEFAULT_API_REGION),
    skill: str | None = Query(None, description="Exact hard skill, tool, or soft skill"),
    limit: int = Query(25, ge=1, le=MAX_JOB_LIMIT),
) -> dict[str, Any]:
    region = _region_or_400(region)
    jobs_path = eligible_jobs_path(region)
    if not jobs_path.exists():
        raise _missing_data(region, jobs_path.name)

    eligible = pd.read_parquet(jobs_path)
    if skill:
        needle = skill.strip().lower()
        mask = eligible.apply(
            lambda row: needle in _skill_tokens(row.get("skills"))
            or needle in _skill_tokens(row.get("soft_skills")),
            axis=1,
        )
        eligible = eligible[mask]

    return {
        "region": region,
        "skill": skill,
        "count": int(len(eligible)),
        "jobs": _job_records(eligible.head(limit)),
    }
