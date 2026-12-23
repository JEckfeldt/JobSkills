"""Load eligible jobs into SQLite and rank skills with SQL queries."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from jobskills.config import (
    DATA_PROCESSED_DIR,
    DEFAULT_BUILD_REGION,
    ELIGIBLE_JOBS_FILENAME,
    ELIGIBLE_JOBS_US_FILENAME,
    SQL_DIR,
    SQL_HARD_SKILL_RANKINGS_FILENAME,
    SQL_HARD_SKILL_RANKINGS_US_FILENAME,
    SQL_SOFT_SKILL_RANKINGS_FILENAME,
    SQL_SOFT_SKILL_RANKINGS_US_FILENAME,
    SQL_TOOL_RANKINGS_FILENAME,
    SQL_TOOL_RANKINGS_US_FILENAME,
    SQLITE_FILENAME,
    SQLITE_US_FILENAME,
)
from jobskills.extract import skill_category
from jobskills.filter_postings import normalize_region


def _eligible_jobs_path(region: str) -> Path:
    filename = ELIGIBLE_JOBS_FILENAME if region == "socal" else ELIGIBLE_JOBS_US_FILENAME
    return DATA_PROCESSED_DIR / filename


def sqlite_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = SQLITE_FILENAME if region == "socal" else SQLITE_US_FILENAME
    return DATA_PROCESSED_DIR / filename


def sql_hard_skill_rankings_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = (
        SQL_HARD_SKILL_RANKINGS_FILENAME if region == "socal" else SQL_HARD_SKILL_RANKINGS_US_FILENAME
    )
    return DATA_PROCESSED_DIR / filename


def sql_tool_rankings_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = SQL_TOOL_RANKINGS_FILENAME if region == "socal" else SQL_TOOL_RANKINGS_US_FILENAME
    return DATA_PROCESSED_DIR / filename


def sql_soft_skill_rankings_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = (
        SQL_SOFT_SKILL_RANKINGS_FILENAME if region == "socal" else SQL_SOFT_SKILL_RANKINGS_US_FILENAME
    )
    return DATA_PROCESSED_DIR / filename


def _read_sql(name: str) -> str:
    return (SQL_DIR / name).read_text(encoding="utf-8")


def _skill_parts(value: object) -> list[str]:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return []
    return [part for part in str(value).split("|") if part]


def _jobs_frame(eligible: pd.DataFrame) -> pd.DataFrame:
    jobs = pd.DataFrame(
        {
            "job_id": eligible["global_id"].astype(str),
            "title": eligible.get("title"),
            "company": eligible.get("company"),
            "location": eligible.get("location"),
            "min_years": eligible.get("min_years"),
            "skills": eligible.get("skills"),
            "soft_skills": eligible.get("soft_skills"),
            "eligibility_reason": eligible.get("eligibility_reason"),
            "skill_group_id": eligible.get("skill_group_id"),
            "unified_title": eligible.get("unified_title"),
        }
    )
    return jobs


def _skill_rows(eligible: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    hard_rows: list[dict[str, str]] = []
    soft_rows: list[dict[str, str]] = []
    for job_id, skills, soft_skills in zip(
        eligible["global_id"].astype(str),
        eligible.get("skills", pd.Series(dtype=str)),
        eligible.get("soft_skills", pd.Series(dtype=str)),
        strict=False,
    ):
        for skill in _skill_parts(skills):
            hard_rows.append(
                {"job_id": job_id, "skill": skill, "category": skill_category(skill)}
            )
        for skill in _skill_parts(soft_skills):
            soft_rows.append({"job_id": job_id, "skill": skill})
    hard = pd.DataFrame(hard_rows, columns=["job_id", "skill", "category"])
    soft = pd.DataFrame(soft_rows, columns=["job_id", "skill"])
    return hard, soft


def load_jobs_into_sqlite(eligible: pd.DataFrame, db_path: Path) -> Path:
    """Create a SQLite database of eligible jobs and exploded skill rows."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()

    jobs = _jobs_frame(eligible)
    hard_skills, soft_skills = _skill_rows(eligible)
    with sqlite3.connect(db_path) as connection:
        connection.executescript(_read_sql("schema.sql"))
        jobs.to_sql("jobs", connection, if_exists="append", index=False)
        if not hard_skills.empty:
            hard_skills.to_sql("job_skills", connection, if_exists="append", index=False)
        if not soft_skills.empty:
            soft_skills.to_sql("job_soft_skills", connection, if_exists="append", index=False)
        connection.commit()
    return db_path


def _empty_rankings() -> pd.DataFrame:
    return pd.DataFrame(columns=["skill", "postings", "share"])


def query_rankings(db_path: Path, query_name: str) -> pd.DataFrame:
    """Run one ranking query against a loaded SQLite database."""
    with sqlite3.connect(db_path) as connection:
        job_count = connection.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
        if job_count == 0:
            return _empty_rankings()
        rankings = pd.read_sql_query(_read_sql(query_name), connection)
    if rankings.empty:
        return _empty_rankings()
    rankings["postings"] = rankings["postings"].astype(int)
    rankings["share"] = rankings["share"].astype(float)
    return rankings


@dataclass(frozen=True)
class SqlRankingResult:
    """SQLite database and SQL ranking files for one region."""

    db_path: Path
    hard_rankings_path: Path
    tool_rankings_path: Path
    soft_rankings_path: Path
    hard_rankings: pd.DataFrame
    tool_rankings: pd.DataFrame
    soft_rankings: pd.DataFrame


def write_sql_rankings(
    eligible: pd.DataFrame,
    region: str = DEFAULT_BUILD_REGION,
    output_dir: Path | None = None,
) -> SqlRankingResult:
    """Load eligible jobs into SQLite, run the ranking queries, and save CSVs."""
    region = normalize_region(region)
    processed_dir = output_dir or DATA_PROCESSED_DIR
    processed_dir.mkdir(parents=True, exist_ok=True)

    db_path = processed_dir / sqlite_path(region).name
    hard_path = processed_dir / sql_hard_skill_rankings_path(region).name
    tool_path = processed_dir / sql_tool_rankings_path(region).name
    soft_path = processed_dir / sql_soft_skill_rankings_path(region).name

    load_jobs_into_sqlite(eligible, db_path)
    hard_rankings = query_rankings(db_path, "hard_skill_rankings.sql")
    tool_rankings = query_rankings(db_path, "tool_rankings.sql")
    soft_rankings = query_rankings(db_path, "soft_skill_rankings.sql")
    hard_rankings.to_csv(hard_path, index=False)
    tool_rankings.to_csv(tool_path, index=False)
    soft_rankings.to_csv(soft_path, index=False)
    return SqlRankingResult(
        db_path=db_path,
        hard_rankings_path=hard_path,
        tool_rankings_path=tool_path,
        soft_rankings_path=soft_path,
        hard_rankings=hard_rankings,
        tool_rankings=tool_rankings,
        soft_rankings=soft_rankings,
    )


def build_sql_rankings(
    source: Path | None = None,
    region: str = DEFAULT_BUILD_REGION,
) -> SqlRankingResult:
    """Build SQL rankings from an existing eligible-job parquet file."""
    region = normalize_region(region)
    input_path = source or _eligible_jobs_path(region)
    if not input_path.exists():
        raise FileNotFoundError(
            f"Missing {input_path}. Run `python -m jobskills build-eligible --region {region}` first."
        )
    eligible = pd.read_parquet(input_path)
    return write_sql_rankings(eligible, region=region)
