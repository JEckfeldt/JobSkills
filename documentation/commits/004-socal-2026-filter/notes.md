# 004 — 2026 Southern California filter

- **Commit:** `5c9c99c`
- **Date:** 2026-12-17
- **Message:** Download Built In postings and filter the 2026 Southern California slice

## What was added

### Collection commands

- `python -m jobskills download` saves the Built In Parquet snapshot to `data/raw/builtin_jobs.parquet`
- `python -m jobskills filter-socal-2026` writes `data/interim/socal_2026_builtin.parquet` and title counts

### Location matching

- Expanded the Southern California city list with places that appeared in the snapshot, including Beverly Hills, Brea, Ontario, Riverside, and Hawthorne
- Required California context so lookalike places such as Pasadena, TX, Norwalk, CT, and Orangeburg, SC are dropped

### Local results

These files stay out of git:

- Raw snapshot: 323,458 Built In rows
- Filtered slice: 10,442 postings dated 2026-03-13 through 2026-12-17
- 10,359 rows have a usable description
- 8,551 unique titles and 3,655 companies
- A conservative CS-like title check found 709 rows

### Tests and docs

- Added filter tests and extra location tests
- Updated the README setup steps and project status

## What this commit does not include

- CS title grouping
- Skill extraction
- Years-of-experience extraction
- The cleaned analysis dataset
