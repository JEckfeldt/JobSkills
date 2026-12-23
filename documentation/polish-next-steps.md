# Highest-value polish steps

These steps make JobSkills stronger as a portfolio project. SQL, API, CI/CD, and the ranking notebook are now in place. An optional LLM pass is the remaining item.

## Already in place

- Python pipeline for Built In 2026 postings
- Southern California and US filters
- Eligible CS jobs, hard skills, soft skills, groups, and rankings
- pytest coverage for the current extract, filter, SQL, and API rules
- Resume skill brief in `documentation/resume-skill-brief.md`
- GitHub Actions, a read-only API, and a US ranking notebook

## Step 1. Finish the repo presentation

Done. The README now includes the US ranking highlights, dataset counts, and rebuild commands. Data files stay out of git.

## Step 2. Add SQL rankings

Done. Eligible jobs load into SQLite, and the queries in `sql/` write hard-skill, tool, and soft-skill rankings next to the pandas CSV rankings. Rebuild with `python -m jobskills rank-sql --region us`.

## Step 3. Add GitHub Actions tests

Done. `.github/workflows/tests.yml` installs the package and runs `pytest` on push and pull request.

## Step 4. Add a small read-only API

Done. `python -m jobskills serve` starts FastAPI endpoints for rankings and jobs filtered by skill. The API stays local and read-only.

## Step 5. Add one notebook or chart page

Done. `notebooks/us_skill_rankings.ipynb` shows the US hard-skill, tool, and soft-skill rankings, including 4,132 eligible US jobs, Python 44%, SQL 30%, and API 26%.

## Step 6. Optional LLM pass

- Use an LLM only for a useful second pass, such as the jobs with no extracted skills or a short summary of each skill group
- Do not add an LLM only to list it on a resume

## Later, not first

- More job sources such as Greenhouse, Lever, or Ashby
- A full web app
- Cloud tools the project does not actually use
