# Highest-value polish steps

These are the next steps that make JobSkills stronger as a portfolio project. They add skills the current code does not yet demonstrate: SQL, API, and CI/CD. LLM work comes after those.

Do these in order. Stop after step 4 if the goal is a resume-ready project soon.

## Already in place

- Python pipeline for Built In 2026 postings
- Southern California and US filters
- Eligible CS jobs, hard skills, soft skills, groups, and rankings
- pytest coverage for the current extract and filter rules
- Resume skill brief in `documentation/resume-skill-brief.md`

## Step 1. Finish the repo presentation

- Keep the README accurate after each change
- Put the US ranking highlights in the README so the project can be understood without running it
- Keep data files out of git and document the rebuild commands

## Step 2. Add SQL rankings

- Load the eligible US jobs into SQLite or DuckDB
- Write SQL queries for the most common hard skills, tools, and soft skills
- Save the query results next to the current CSV rankings
- This makes SQL a real project skill

## Step 3. Add GitHub Actions tests

- Add a workflow that installs the package and runs `pytest` on push and pull request
- This is enough CI/CD for the current repo

## Step 4. Add a small read-only API

- Add FastAPI endpoints for US rankings and jobs filtered by skill
- Keep it local and read-only
- This makes API a real project skill

## Step 5. Add one notebook or chart page

- Show the US hard-skill, tool, and soft-skill rankings
- Include the main counts: 4,132 eligible US jobs, Python 44%, SQL 30%, API 26%

## Step 6. Optional LLM pass

- Use an LLM only for a useful second pass, such as the jobs with no extracted skills or a short summary of each skill group
- Do not add an LLM only to list it on a resume

## Later, not first

- More job sources such as Greenhouse, Lever, or Ashby
- A full web app
- Cloud tools the project does not actually use
