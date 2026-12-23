# Project status

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

See [documentation/README.md](README.md) for the other notes in this folder.

## Current state

Candidate-specific datasets are built locally for Southern California and the whole United States. 2026 postings were reduced to CS roles that fit the current profile, then grouped by hard skills. Soft skills are stored separately, and each region has pandas rankings plus SQL rankings from a local SQLite database. Location is selected with `--region socal` or `--region us`. GitHub Actions runs the tests, a local API serves the rankings, and a notebook charts the US results.

| Area | Status |
| --- | --- |
| Project README | Updated |
| Python package layout | In place |
| Virtual environment and dependencies | In place locally |
| Southern California and US location helpers | In place |
| Selectable `--region socal` or `--region us` | In place |
| Unit tests | Location, filter, extraction, eligibility, SQL, and API tests passing |
| Documentation of commits | In place |
| Built In dataset download | Done locally in `data/raw/builtin_jobs.parquet` |
| 2026 Southern California filter | Done locally in `data/interim/socal_2026_builtin.parquet` |
| 2026 United States filter | Done locally in `data/interim/us_2026_builtin.parquet` |
| Skill, experience, and degree extraction | Focused tools and core soft skills included |
| Eligible CS job datasets | Done locally for SoCal and the US |
| Skill groups and unifying titles | Done locally for SoCal and the US, using hard skills |
| Hard-skill and soft-skill rankings | Done locally for SoCal and the US |
| SQLite database and SQL skill rankings | Done locally for SoCal and the US |
| GitHub Actions pytest workflow | In place |
| Read-only rankings API | In place |
| US skill-ranking notebook | In place at `notebooks/us_skill_rankings.ipynb` |
| Resume skill brief | In place at `documentation/resume-skill-brief.md` |
| Resume project brief | In place at `documentation/resume-project-brief.md` |
| README ranking highlights | In place |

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
| Skill groups | 75 | 459 |
| Jobs with no extracted hard skills | 12 | 548 |
| Jobs with no extracted soft skills | 10 | 427 |

The raw, interim, and processed data files stay local and are ignored by git.

## Decisions so far

- Start with public job-posting datasets, then add APIs or site collection only if needed
- Use postings from 2025 or 2026 only; the current slices keep 2026 rows
- Supported locations: Southern California and the whole United States
- Location is selected with `--region socal` or `--region us`
- Group jobs by hard skills and years of experience, then assign unifying titles
- Keep soft skills in a separate column from hard skills
- Keep only jobs that fit the current candidate profile
- Primary source: Stapply Built In snapshot
- Environment: Python 3.12, `venv`, and pip with `requirements.txt`

## Next steps

The portfolio polish order is in [polish-next-steps.md](polish-next-steps.md).

1. Optional LLM pass for jobs with no extracted skills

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
| [007-tools-soft-skills-rankings](commits/007-tools-soft-skills-rankings/notes.md) | `e9ab833` | Added common tools, a soft-skill column, and skill rankings |
| [008-resume-skill-brief](commits/008-resume-skill-brief/notes.md) | `b19866f` | Added the US resume skill brief and clone/rebuild notes |
| [009-repo-cleanup-polish-steps](commits/009-repo-cleanup-polish-steps/notes.md) | `39f645b` | Cleaned up names and docs, and listed the next polish steps |
| [010-readme-ranking-highlights](commits/010-readme-ranking-highlights/notes.md) | `8d742d1` | Added US ranking highlights to the README |
| [011-sql-rankings](commits/011-sql-rankings/notes.md) | `8d37f77` | Added SQL rankings from a local SQLite database |
| [012-ci-api-notebook](commits/012-ci-api-notebook/notes.md) | `9e8ac52` | Added GitHub Actions, a read-only API, and a US ranking notebook |
| [013-resume-project-brief](commits/013-resume-project-brief/notes.md) | `da59745` | Added a JobSkills project brief for the resume agent |
