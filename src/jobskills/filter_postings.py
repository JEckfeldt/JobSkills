"""Filter Built In postings to the first 2026 Southern California slice."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from jobskills.config import (
    DATA_INTERIM_DIR,
    SOCAL_2026_FILENAME,
    SOCAL_2026_TITLES_FILENAME,
    TARGET_YEAR,
)
from jobskills.download import builtin_raw_path
from jobskills.locations import is_southern_california

KEEP_COLUMNS = [
    "global_id",
    "url",
    "title",
    "company",
    "location",
    "country_iso",
    "is_remote",
    "workplace_type",
    "employment_type",
    "department",
    "job_category",
    "description",
    "posted_at",
    "salary_min",
    "salary_max",
    "salary_currency",
    "salary_period",
    "experience",
    "skill_requirements",
]


def socal_2026_path() -> Path:
    return DATA_INTERIM_DIR / SOCAL_2026_FILENAME


def socal_2026_titles_path() -> Path:
    return DATA_INTERIM_DIR / SOCAL_2026_TITLES_FILENAME


def load_builtin_postings(path: Path | None = None) -> pd.DataFrame:
    source = path or builtin_raw_path()
    if not source.exists():
        raise FileNotFoundError(
            f"Missing {source}. Run `python -m jobskills download` first."
        )
    return pd.read_parquet(source)


def filter_socal_year(df: pd.DataFrame, year: int = TARGET_YEAR) -> pd.DataFrame:
    posted = pd.to_datetime(df["posted_at"], utc=True, errors="coerce")
    year_mask = posted.dt.year == year
    location_mask = df["location"].map(is_southern_california)
    filtered = df.loc[year_mask & location_mask].copy()
    available = [column for column in KEEP_COLUMNS if column in filtered.columns]
    filtered = filtered[available]
    filtered["posted_at"] = posted.loc[filtered.index]
    return filtered.reset_index(drop=True)


def title_counts(df: pd.DataFrame) -> pd.DataFrame:
    counts = (
        df["title"]
        .fillna("")
        .str.strip()
        .replace("", pd.NA)
        .dropna()
        .value_counts()
        .rename_axis("title")
        .reset_index(name="postings")
    )
    return counts


def build_socal_2026_slice(source: Path | None = None) -> tuple[Path, Path, pd.DataFrame]:
    DATA_INTERIM_DIR.mkdir(parents=True, exist_ok=True)
    postings = load_builtin_postings(source)
    filtered = filter_socal_year(postings)
    output = socal_2026_path()
    titles_output = socal_2026_titles_path()
    filtered.to_parquet(output, index=False)
    title_counts(filtered).to_csv(titles_output, index=False)
    return output, titles_output, filtered
