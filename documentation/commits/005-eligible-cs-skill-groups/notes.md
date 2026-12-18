# 005 — Eligible CS jobs and skill groups

- **Commit:** `7270895`
- **Date:** 2026-12-18
- **Message:** Extract requirements and keep CS jobs that match the candidate profile

## What was added

### Extraction and eligibility

- `src/jobskills/extract.py` pulls skills, years of experience, and degree requirements from posting text
- `src/jobskills/roles.py` keeps computer science and related tech titles
- `src/jobskills/eligibility.py` keeps jobs that fit the current profile:
  - bachelor's with 2 years or less
  - master's with no experience
  - low stated experience
  - unstated requirements only when the posting looks entry-level, junior, new grad, or internship
- Senior, staff, principal, manager, and lead titles are dropped

### Grouping and export

- `src/jobskills/group.py` clusters eligible jobs by shared skills and assigns a unifying title
- `python -m jobskills build-eligible` writes local files:
  - `data/processed/eligible_cs_jobs.parquet`
  - `data/processed/skill_groups.csv`

### Local results

- 10,442 Southern California 2026 postings in
- 195 eligible CS jobs kept
- 59 skill groups
- 35 eligible jobs had no extracted skills

### Tests and docs

- Added `tests/test_extract_eligibility.py`
- Updated the README and project status

## What this commit does not include

- A larger skill dictionary
- Tighter merging of similar skill groups
- The processed data files, which stay local and out of git
