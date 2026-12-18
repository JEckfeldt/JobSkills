# Project status

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

## Current state

The Built In snapshot is downloaded locally and filtered to 2026 Southern California postings. Skill extraction, years-of-experience extraction, and the cleaned analysis dataset have not started yet.

| Area | Status |
| --- | --- |
| Project README | Updated |
| Python package layout | In place |
| Virtual environment and dependencies | In place locally |
| Southern California location helpers | Tightened to require California context |
| Unit tests | Location and filter tests passing |
| Documentation of commits | In place |
| Built In dataset download | Done locally in `data/raw/builtin_jobs.parquet` |
| 2026 Southern California filter | Done locally in `data/interim/socal_2026_builtin.parquet` |
| Cleaning and extraction pipeline | Not started |
| Cleaned analysis dataset | Not started |

## First 2026 Southern California slice

Source: Stapply Built In snapshot downloaded on 2026-12-17.

| Measure | Value |
| --- | --- |
| Built In rows in the snapshot | 323,458 |
| 2026 Southern California postings kept | 10,442 |
| Rows with a usable description | 10,359 |
| Posted date range | 2026-03-13 to 2026-12-17 |
| Unique titles | 8,551 |
| Unique companies | 3,655 |
| Conservative CS-like titles | 709 |

Built In includes many non-engineering roles at tech companies, such as account executive and executive assistant. Title grouping and CS filtering will use the observed titles rather than a preset list.

The raw and interim data files stay local and are ignored by git.

## Decisions so far

- Start with public job-posting datasets, then add APIs or site collection only if needed
- Use postings from 2025 or 2026 only; the first slice keeps 2026 rows
- First location slice: Southern California, San Diego through Los Angeles
- First deliverable: a cleaned dataset of titles, skills, and years of experience
- Job-title groups will be decided later from the collected data
- Primary source: Stapply Built In snapshot, because it is current, tech-focused, and includes full descriptions
- Environment: Python 3.12, `venv`, and pip with `requirements.txt`

## Next steps

1. Decide how tightly to keep CS titles from the 10,442-row slice
2. Extract skills and years of experience from descriptions
3. Export the first cleaned dataset

## Commit log

Each commit has a folder under `documentation/commits/` that records what was added.

| Folder | Commit | Summary |
| --- | --- | --- |
| [001-initial-commit](commits/001-initial-commit/notes.md) | `a17b215` | Created the repository with a short README |
| [002-python-boilerplate](commits/002-python-boilerplate/notes.md) | `a716c1b` | Added the Python project scaffold, gitignore, tests, and documentation |
| [003-record-boilerplate-hash](commits/003-record-boilerplate-hash/notes.md) | `8ab2040` | Recorded the boilerplate commit hash in the documentation notes |
| [004-socal-2026-filter](commits/004-socal-2026-filter/notes.md) | `5c9c99c` | Downloaded Built In and filtered 2026 Southern California postings |
