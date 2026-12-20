"""Filter Built In postings by year and location."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from jobskills.config import (
    DATA_INTERIM_DIR,
    DEFAULT_BUILD_REGION,
    SOCAL_2026_FILENAME,
    SOCAL_2026_TITLES_FILENAME,
    SUPPORTED_REGIONS,
    TARGET_YEAR,
    US_2026_FILENAME,
    US_2026_TITLES_FILENAME,
)
from jobskills.download import builtin_raw_path
from jobskills.locations import is_southern_california, is_united_states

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


def normalize_region(region: str | None) -> str:
    value = (region or DEFAULT_BUILD_REGION).strip().lower()
    if value not in SUPPORTED_REGIONS:
        supported = ", ".join(SUPPORTED_REGIONS)
        raise ValueError(f"Unsupported region '{region}'. Use one of: {supported}")
    return value


def region_slice_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = SOCAL_2026_FILENAME if region == "socal" else US_2026_FILENAME
    return DATA_INTERIM_DIR / filename


def region_titles_path(region: str = DEFAULT_BUILD_REGION) -> Path:
    region = normalize_region(region)
    filename = SOCAL_2026_TITLES_FILENAME if region == "socal" else US_2026_TITLES_FILENAME
    return DATA_INTERIM_DIR / filename


def socal_2026_path() -> Path:
    return region_slice_path("socal")


def socal_2026_titles_path() -> Path:
    return region_titles_path("socal")


def load_builtin_postings(path: Path | None = None) -> pd.DataFrame:
    source = path or builtin_raw_path()
    if not source.exists():
        raise FileNotFoundError(
            f"Missing {source}. Run `python -m jobskills download` first."
        )
    return pd.read_parquet(source)


def _location_mask(df: pd.DataFrame, region: str) -> pd.Series:
    if region == "socal":
        return df["location"].map(is_southern_california)
    country = df["country_iso"] if "country_iso" in df.columns else pd.Series([None] * len(df))
    return pd.Series(
        [
            is_united_states(location, country_iso)
            for location, country_iso in zip(df["location"], country, strict=False)
        ],
        index=df.index,
    )


def filter_region_year(
    df: pd.DataFrame,
    region: str = DEFAULT_BUILD_REGION,
    year: int = TARGET_YEAR,
) -> pd.DataFrame:
    region = normalize_region(region)
    posted = pd.to_datetime(df["posted_at"], utc=True, errors="coerce")
    year_mask = posted.dt.year == year
    filtered = df.loc[year_mask & _location_mask(df, region)].copy()
    available = [column for column in KEEP_COLUMNS if column in filtered.columns]
    filtered = filtered[available]
    filtered["posted_at"] = posted.loc[filtered.index]
    filtered["region"] = region
    return filtered.reset_index(drop=True)


def filter_socal_year(df: pd.DataFrame, year: int = TARGET_YEAR) -> pd.DataFrame:
    return filter_region_year(df, region="socal", year=year)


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


def build_region_slice(
    region: str = DEFAULT_BUILD_REGION,
    source: Path | None = None,
) -> tuple[Path, Path, pd.DataFrame]:
    region = normalize_region(region)
    DATA_INTERIM_DIR.mkdir(parents=True, exist_ok=True)
    postings = load_builtin_postings(source)
    filtered = filter_region_year(postings, region=region)
    output = region_slice_path(region)
    titles_output = region_titles_path(region)
    filtered.to_parquet(output, index=False)
    title_counts(filtered).to_csv(titles_output, index=False)
    return output, titles_output, filtered


def build_socal_2026_slice(source: Path | None = None) -> tuple[Path, Path, pd.DataFrame]:
    return build_region_slice("socal", source=source)
