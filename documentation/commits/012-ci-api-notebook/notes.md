# 012 — GitHub Actions, read-only API, and ranking notebook

- **Commit:** `9e8ac52`
- **Date:** 2026-12-22
- **Message:** Add GitHub Actions, a read-only API, and a US ranking notebook

## What was added

- GitHub Actions workflow that installs the package and runs `pytest` on push and pull request
- Local read-only FastAPI endpoints for hard skills, tools, soft skills, and jobs filtered by skill
- `python -m jobskills serve` to start the API
- `notebooks/us_skill_rankings.ipynb` with US ranking charts
- API tests and README/docs updates for the new steps

## What this commit does not include

- An optional LLM pass
- A public deployment of the API
- The local processed data files
