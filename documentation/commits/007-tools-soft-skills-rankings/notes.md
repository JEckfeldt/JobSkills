# 007 — Focused tools, soft skills, and rankings

- **Commit:** `e9ab833`
- **Date:** 2026-12-21
- **Message:** Add common tools, a soft-skill column, and skill rankings

## What was added

### Hard-skill dictionary

- Added APIs, Excel, Jira, Windows, PowerShell, ETL, Snowflake, and LLMs
- Short names still use whole-word matching, so “excellent” does not count as Excel

### Soft skills

- Added a separate `soft_skills` column for communication, collaboration, problem-solving, analytical thinking, attention to detail, and documentation
- Skill groups still use hard skills only

### Rankings

- `python -m jobskills build-eligible` now writes hard-skill and soft-skill ranking files for the selected region

### Local results

- Southern California: 195 eligible jobs, 75 skill groups, 12 jobs with no hard skills, 10 with no soft skills
- United States: 4,132 eligible jobs, 459 skill groups, 548 jobs with no hard skills, 427 with no soft skills
- US top hard skills: Python, SQL, API, Git, AWS
- US top soft skills: communication, collaboration, documentation, problem-solving, analytical thinking

### Tests and docs

- Added extraction and ranking tests
- Updated the README and project status

## What this commit does not include

- A larger skill dictionary beyond the focused tool list
- Tighter merging of similar skill groups
- The processed data files, which stay local and out of git
