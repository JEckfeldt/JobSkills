"""Download the public Built In job snapshot."""

from __future__ import annotations

from pathlib import Path

import requests

from jobskills.config import BUILTIN_PARQUET_URL, BUILTIN_RAW_FILENAME, DATA_RAW_DIR


def builtin_raw_path() -> Path:
    return DATA_RAW_DIR / BUILTIN_RAW_FILENAME


def download_builtin_snapshot(force: bool = False) -> Path:
    """Download the Built In Parquet file into data/raw/."""
    DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
    destination = builtin_raw_path()
    if destination.exists() and destination.stat().st_size > 0 and not force:
        return destination

    with requests.get(BUILTIN_PARQUET_URL, stream=True, timeout=120) as response:
        response.raise_for_status()
        tmp_path = destination.with_suffix(".parquet.part")
        with tmp_path.open("wb") as handle:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    handle.write(chunk)
        tmp_path.replace(destination)
    return destination
