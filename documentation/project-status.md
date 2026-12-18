# Project status

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

## Current state

The repository has the Python boilerplate in place. Dataset download, cleaning, skill extraction, and the first cleaned export have not started yet.

| Area | Status |
| --- | --- |
| Project README | Updated |
| Python package layout | In place |
| Virtual environment and dependencies | In place locally |
| Southern California location helpers | In place |
| Unit tests | Location tests passing |
| Documentation of commits | In place |
| 2025-2026 Built In dataset download | Not started |
| Cleaning and extraction pipeline | Not started |
| Cleaned analysis dataset | Not started |

## Decisions so far

- Start with public job-posting datasets, then add APIs or site collection only if needed
- Use postings from 2025 or 2026 only
- First location slice: Southern California, San Diego through Los Angeles
- First deliverable: a cleaned dataset of titles, skills, and years of experience
- Job-title groups will be decided later from the collected data
- Primary source: Stapply Built In snapshot, because it is current, tech-focused, and includes full descriptions
- Environment: Python 3.12, `venv`, and pip with `requirements.txt`

## Next steps

1. Download the Built In Parquet snapshot into `data/raw/`
2. Filter to Southern California and inspect CS titles
3. Extract skills and years of experience from descriptions
4. Export the first cleaned dataset

## Commit log

Each commit has a folder under `documentation/commits/` that records what was added.

| Folder | Commit | Summary |
| --- | --- | --- |
| [001-initial-commit](commits/001-initial-commit/notes.md) | `a17b215` | Created the repository with a short README |
| [002-python-boilerplate](commits/002-python-boilerplate/notes.md) | `a716c1b` | Added the Python project scaffold, gitignore, tests, and documentation |
| [003-record-boilerplate-hash](commits/003-record-boilerplate-hash/notes.md) | `8ab2040` | Recorded the boilerplate commit hash in the documentation notes |
