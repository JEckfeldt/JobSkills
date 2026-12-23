# 011 — SQL rankings

- **Commit:** `8d37f77`
- **Date:** 2026-12-22
- **Message:** Add SQL rankings from a local SQLite database

## What was added

- SQLite schema and ranking queries in `sql/`
- `python -m jobskills rank-sql --region socal|us` to load eligible jobs and write SQL rankings
- `build-eligible` now also writes the SQLite database and SQL ranking files
- Hard skills, tools, and soft skills ranked separately
- Tests that compare SQL counts with the pandas rankings
- README, project status, and polish notes updated for the SQL step

## Local results

- US SQL rankings match the pandas counts: Python 1,812, SQL 1,245, API 1,087, Git 943, AWS 899
- Southern California SQL rankings were also written locally

## What this commit does not include

- GitHub Actions
- A read-only API
- The local SQLite databases and ranking CSV files
