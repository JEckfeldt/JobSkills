# Resume project brief: JobSkills

Use this document as the project input for a resume rewrite. It describes JobSkills in its current form: what was built, which skills the project actually uses, the measured results, and the claims a resume agent must not make.

This is evidence for one project. It is not a complete resume. Pair it with [`resume-skill-brief.md`](resume-skill-brief.md), which reports which skills employers ask for.

## Instructions for the resume agent

1. Read the candidate's current resume, projects, and experience first.
2. Use this brief only for JobSkills bullets, project lists, and skill evidence from this repo.
3. Use [`resume-skill-brief.md`](resume-skill-brief.md) for job-market demand. Do not treat market demand as proof that this project used those skills.
4. List a skill only if this brief says the project used it, or the candidate has other real evidence.
5. Do not invent users, production traffic, cloud deployment, model accuracy, or business impact.
6. Prefer concrete project facts: 2026 Built In postings, 4,132 eligible US jobs, SQL rankings, a read-only API, and GitHub Actions tests.
7. Keep the wording aimed at entry-level CS, software, data, and related tech roles.
8. If a high-demand skill is missing from this project, note it as a gap. Do not fabricate it.

## Project identity

| Item | Value |
| --- | --- |
| Name | JobSkills |
| Type | Python data pipeline and analysis project |
| Repo | https://github.com/JEckfeldt/JobSkills |
| Purpose | Collect 2026 CS job postings and measure requested skills, tools, years of experience, and related requirements |
| Current form | Local rebuildable pipeline with SQL rankings, a read-only API, tests, GitHub Actions, and a ranking notebook |
| Data in git | No. Source, interim, and processed files stay local |

## What the project does

1. Downloads the public Stapply Built In snapshot.
2. Filters 2026 postings for Southern California or the whole United States.
3. Extracts hard skills, tools, soft skills, years of experience, and degree requirements from posting text.
4. Keeps CS roles that fit the current candidate profile.
5. Groups eligible jobs by shared hard skills and assigns a unifying title.
6. Writes pandas rankings, a SQLite database, and SQL rankings.
7. Serves rankings and jobs filtered by skill through a local read-only API.
8. Charts the US rankings in a notebook.

```text
Built In snapshot -> 2026 region slice -> eligible CS jobs -> skill groups and rankings -> SQL rankings -> API and notebook
```

## Skills this project actually used

These are fair to list as project skills if the resume format includes a skills section or project tech line.

**Core**

- Python
- pandas
- NumPy
- SQL
- SQLite
- pytest
- Git
- GitHub
- GitHub Actions
- FastAPI
- API design for a local read-only service

**Also used**

- PyArrow / Parquet
- Regular expressions for text extraction
- Jupyter
- matplotlib
- seaborn
- Command-line pipeline design
- Data cleaning and eligibility filtering
- Documentation

**CI/CD wording that is honest**

- GitHub Actions runs `pytest` on push and pull request.
- This is a test workflow, not a full deploy pipeline.

**API wording that is honest**

- FastAPI serves local read-only endpoints for rankings and jobs filtered by skill.
- The API is not publicly deployed.

## Skills this project did not use

Do not list these as JobSkills skills:

- AWS, Azure, or GCP
- Docker or Kubernetes
- JavaScript, TypeScript, React, Java, C++, or C#
- LLM, NLP model training, or prompt pipelines
- Spark, Snowflake, or a production data warehouse
- LinkedIn scraping
- Greenhouse, Lever, or Ashby collection
- A public web app
- Excel, Power BI, or Tableau as analysis tools

The project measured demand for several of those skills. Measuring demand is not the same as using them.

## Dataset and results

Source: Stapply Built In snapshot downloaded on 2026-12-17. The local file has 323,458 postings. Structured skill and experience columns were empty, so requirements were extracted from description text.

| Measure | Southern California | United States |
| --- | --- | --- |
| 2026 postings | 10,442 | 188,109 |
| CS-titled postings checked | 970 | 20,608 |
| Eligible CS jobs kept | 195 | 4,132 |
| Skill groups | 75 | 459 |
| Jobs with no extracted hard skills or tools | 12 | 548 |
| Jobs with no extracted soft skills | 10 | 427 |

US eligible jobs are dated 2026-02-19 through 2026-12-17. Of the 4,132 US jobs, 2,773 stated 2 years of experience or less, and 1,359 had unstated years and were kept as entry-level.

### US findings the resume can mention

Share is the percent of the 4,132 eligible US jobs that mention the item.

| Rank | Hard skill | Jobs | Share |
| --- | --- | --- | --- |
| 1 | Python | 1,812 | 43.9% |
| 2 | SQL | 1,245 | 30.1% |
| 3 | API | 1,087 | 26.3% |
| 4 | CI/CD | 736 | 17.8% |

| Rank | Tool | Jobs | Share |
| --- | --- | --- | --- |
| 1 | Git | 943 | 22.8% |
| 2 | AWS | 899 | 21.8% |
| 3 | Azure | 716 | 17.3% |

| Rank | Soft skill | Jobs | Share |
| --- | --- | --- | --- |
| 1 | Communication | 2,713 | 65.7% |
| 2 | Collaboration | 2,556 | 61.9% |
| 3 | Documentation | 1,614 | 39.1% |

SQL rankings matched the pandas counts. The API returned the same US leaders: Python first among hard skills, Git first among tools, and communication first among soft skills.

## Candidate profile used to build the dataset

- Bachelor's degree and master's degree
- About 1 year as a research assistant and 3 months as an intern
- CS and related tech roles only
- Keep bachelor's with 2 years or less, master's with little or no experience, or entry-level / junior / new grad / internship roles when requirements are unstated
- Drop senior, staff, principal, manager, and lead titles

## Suggested project bullets

Use only the bullets that fit the resume length. Keep the numbers as written.

- Built a Python pipeline that filtered 2026 Built In job postings and kept 4,132 US CS roles matching an early-career profile.
- Extracted hard skills, tools, soft skills, years of experience, and degree requirements from posting text, then grouped similar jobs by shared hard skills.
- Loaded eligible jobs into SQLite and wrote SQL rankings for hard skills, tools, and soft skills; Python appeared in 43.9% of eligible US jobs, SQL in 30.1%, and APIs in 26.3%.
- Added a local FastAPI service for rankings and jobs filtered by skill, plus pytest coverage and a GitHub Actions workflow that runs the tests on push and pull request.
- Published the findings in a README, resume briefs, and a notebook with US ranking charts.

## Limits the resume agent should respect

- The analysis uses one source, Built In. It is not every 2026 US tech job.
- Keyword matching can miss unusual skill names and jobs whose descriptions never name tools.
- 548 eligible US jobs had no extracted hard skills or tools. 427 had no extracted soft skills.
- The optional LLM pass was not added.
- GitHub Actions is in the repo and runs on push and pull request. Confirm a successful Actions run on GitHub before citing a live CI result.
- Data files are gitignored. A clone can rebuild them; the findings remain in the README and these briefs.
- Do not describe JobSkills as a production system, a deployed cloud app, or an LLM product.

## Related files

- [`resume-skill-brief.md`](resume-skill-brief.md): employer demand rankings for resume targeting
- [`../README.md`](../README.md): setup, pipeline commands, and ranking highlights
- [`project-status.md`](project-status.md): current repo state
- [`../notebooks/us_skill_rankings.ipynb`](../notebooks/us_skill_rankings.ipynb): US ranking charts
