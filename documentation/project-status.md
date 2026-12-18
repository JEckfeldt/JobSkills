# Project status

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

## Current state

The first candidate-specific dataset is built locally. 2026 Southern California postings were reduced to CS roles that fit the current profile, then grouped by shared skills.

| Area | Status |
| --- | --- |
| Project README | Updated |
| Python package layout | In place |
| Virtual environment and dependencies | In place locally |
| Southern California location helpers | In place |
| Unit tests | Location, filter, extraction, and eligibility tests passing |
| Documentation of commits | In place |
| Built In dataset download | Done locally in `data/raw/builtin_jobs.parquet` |
| 2026 Southern California filter | Done locally in `data/interim/socal_2026_builtin.parquet` |
| Skill, experience, and degree extraction | First pass complete |
| Eligible CS job dataset | Done locally in `data/processed/eligible_cs_jobs.parquet` |
| Skill groups and unifying titles | Done locally in `data/processed/skill_groups.csv` |

## Candidate profile used for this pass

- Bachelor's degree and master's degree
- About 1 year as a research assistant and 3 months as an intern
- Keep CS and related tech roles only
- Keep jobs that ask for a bachelor's and 2 years or less, a master's with no experience, or less demanding stated experience
- If experience or degree is unstated, keep the posting only when it looks entry-level, junior, new grad, or internship
- Drop senior, staff, principal, manager, and lead titles

## First eligible slice

| Measure | Value |
| --- | --- |
| 2026 Southern California postings | 10,442 |
| Eligible CS jobs kept | 195 |
| Skill groups | 59 |
| Jobs with no extracted skills | 35 |

The raw, interim, and processed data files stay local and are ignored by git.

## Decisions so far

- Start with public job-posting datasets, then add APIs or site collection only if needed
- Use postings from 2025 or 2026 only; the first slice keeps 2026 rows
- First location slice: Southern California, San Diego through Los Angeles
- Group jobs by skills and years of experience, then assign unifying titles
- Keep only jobs that fit the current candidate profile
- Primary source: Stapply Built In snapshot
- Environment: Python 3.12, `venv`, and pip with `requirements.txt`

## Next steps

1. Review the 195 eligible jobs and 59 skill groups
2. Expand the skill dictionary if important skills are missing
3. Tighten clustering so similar groups merge more cleanly

## Commit log

Each commit has a folder under `documentation/commits/` that records what was added.

| Folder | Commit | Summary |
| --- | --- | --- |
| [001-initial-commit](commits/001-initial-commit/notes.md) | `a17b215` | Created the repository with a short README |
| [002-python-boilerplate](commits/002-python-boilerplate/notes.md) | `a716c1b` | Added the Python project scaffold, gitignore, tests, and documentation |
| [003-record-boilerplate-hash](commits/003-record-boilerplate-hash/notes.md) | `8ab2040` | Recorded the boilerplate commit hash in the documentation notes |
| [004-socal-2026-filter](commits/004-socal-2026-filter/notes.md) | `5c9c99c` | Downloaded Built In and filtered 2026 Southern California postings |
| [005-eligible-cs-skill-groups](commits/005-eligible-cs-skill-groups/notes.md) | `7270895` | Extracted requirements, kept eligible CS jobs, and grouped them by skills |
