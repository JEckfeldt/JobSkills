# 006 — US region option and skill groups

- **Commit:** `0a906ed`
- **Date:** 2026-12-20
- **Message:** Add a US location option and group eligible CS jobs nationwide

## What was added

### Location selection

- `--region socal` and `--region us` on `filter-2026` and `build-eligible`
- Southern California remains the default
- `python -m jobskills filter-socal-2026` still builds the Southern California slice
- `src/jobskills/locations.py` can keep United States postings from `country_iso` or location text

### US grouping

- 2026 United States postings are written locally to `data/interim/us_2026_builtin.parquet`
- Eligible US jobs and skill groups are written locally to:
  - `data/processed/eligible_cs_jobs_us.parquet`
  - `data/processed/skill_groups_us.csv`
- Eligible builds now check CS titles first, which keeps the larger US pass practical

### Local results

- Southern California: 10,442 postings, 970 CS titles, 195 eligible jobs, 59 skill groups
- United States: 188,109 postings, 20,608 CS titles, 4,132 eligible jobs, 347 skill groups
- 986 eligible US jobs had no extracted skills

### Tests and docs

- Added US location and filter tests
- Updated the README and project status

## What this commit does not include

- City or state regions beyond Southern California and the whole US
- A larger skill dictionary
- Tighter merging of similar skill groups
- The interim and processed data files, which stay local and out of git
