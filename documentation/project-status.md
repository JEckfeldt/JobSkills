# Project status

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

## Current state

Candidate-specific datasets are built locally for Southern California and the whole United States. 2026 postings were reduced to CS roles that fit the current profile, then grouped by shared skills. Location is selected with `--region socal` or `--region us`.

| Area | Status |
| --- | --- |
| Project README | Updated |
| Python package layout | In place |
| Virtual environment and dependencies | In place locally |
| Southern California and US location helpers | In place |
| Selectable `--region socal` or `--region us` | In place |
| Unit tests | Location, filter, extraction, and eligibility tests passing |
| Documentation of commits | In place |
| Built In dataset download | Done locally in `data/raw/builtin_jobs.parquet` |
| 2026 Southern California filter | Done locally in `data/interim/socal_2026_builtin.parquet` |
| 2026 United States filter | Done locally in `data/interim/us_2026_builtin.parquet` |
| Skill, experience, and degree extraction | First pass complete |
| Eligible CS job datasets | Done locally for SoCal and the US |
| Skill groups and unifying titles | Done locally for SoCal and the US |

## Candidate profile used for this pass

- Bachelor's degree and master's degree
- About 1 year as a research assistant and 3 months as an intern
- Keep CS and related tech roles only
- Keep jobs that ask for a bachelor's and 2 years or less, a master's with no experience, or less demanding stated experience
- If experience or degree is unstated, keep the posting only when it looks entry-level, junior, new grad, or internship
- Drop senior, staff, principal, manager, and lead titles

## Eligible slices

| Measure | Southern California | United States |
| --- | --- | --- |
| 2026 postings | 10,442 | 188,109 |
| CS-titled postings checked | 970 | 20,608 |
| Eligible CS jobs kept | 195 | 4,132 |
| Skill groups | 59 | 347 |
| Jobs with no extracted skills | 35 | 986 |

The raw, interim, and processed data files stay local and are ignored by git.

## Decisions so far

- Start with public job-posting datasets, then add APIs or site collection only if needed
- Use postings from 2025 or 2026 only; the first slice keeps 2026 rows
- First location slice: Southern California, San Diego through Los Angeles
- Location can also be set to the whole United States with `--region us`
- Group jobs by skills and years of experience, then assign unifying titles
- Keep only jobs that fit the current candidate profile
- Primary source: Stapply Built In snapshot
- Environment: Python 3.12, `venv`, and pip with `requirements.txt`

## Next steps

1. Review the Southern California and US eligible jobs and skill groups
2. Expand the skill dictionary if important skills are missing
3. Tighten clustering so similar groups merge more cleanly
4. Add more city or state regions if a narrower slice than the whole US is useful

## Commit log

Each commit has a folder under `documentation/commits/` that records what was added.

| Folder | Commit | Summary |
| --- | --- | --- |
| [001-initial-commit](commits/001-initial-commit/notes.md) | `a17b215` | Created the repository with a short README |
| [002-python-boilerplate](commits/002-python-boilerplate/notes.md) | `a716c1b` | Added the Python project scaffold, gitignore, tests, and documentation |
| [003-record-boilerplate-hash](commits/003-record-boilerplate-hash/notes.md) | `8ab2040` | Recorded the boilerplate commit hash in the documentation notes |
| [004-socal-2026-filter](commits/004-socal-2026-filter/notes.md) | `5c9c99c` | Downloaded Built In and filtered 2026 Southern California postings |
| [005-eligible-cs-skill-groups](commits/005-eligible-cs-skill-groups/notes.md) | `7270895` | Extracted requirements, kept eligible CS jobs, and grouped them by skills |
| [006-us-region-skill-groups](commits/006-us-region-skill-groups/notes.md) | `0a906ed` | Added a US location option and grouped eligible CS jobs nationwide |
