# 002 — Python boilerplate

- **Commit:** recorded in `documentation/project-status.md` after this commit lands
- **Date:** 2026-12-17
- **Message:** Add Python boilerplate, project docs, and Southern California helpers

## What was added

### Project setup

- Expanded `README.md` with goals, pipeline, 2025-2026 dataset choice, setup steps, and ethics notes
- `.gitignore` for Python, virtualenvs, secrets, raw data, notebooks, and local tooling
- `requirements.txt` and `pyproject.toml` for a Python 3.12 data science project
- `.env.example` for later API keys

### Package and data layout

- `src/jobskills/` package with project paths and Southern California defaults
- `src/jobskills/locations.py` helpers to normalize locations and flag San Diego to Los Angeles postings
- `data/raw/`, `data/interim/`, `data/processed/`, and `data/external/` kept in git with `.gitkeep`
- `notebooks/` placeholder for later exploration
- `tests/test_locations.py` covering the first location helpers

### Documentation

- `documentation/project-status.md` for current state, decisions, and next steps
- `documentation/commits/001-initial-commit/notes.md`
- `documentation/commits/002-python-boilerplate/notes.md`

## What this commit does not include

- The Built In Parquet download
- Cleaning, skill extraction, or experience extraction
- The cleaned analysis dataset
