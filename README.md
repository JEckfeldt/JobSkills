# JobSkills

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

The pipeline filters 2026 Built In postings for Southern California or the whole United States, keeps CS roles that fit the current candidate profile, extracts hard skills and soft skills, and groups jobs by shared hard skills.

The cleaned dataset can answer questions such as:

- Which hard skills, tools, and soft skills show up most often?
- How many years of experience are typically requested?
- How do skill and experience requirements differ across locations?
- Which jobs cluster together because they ask for similar hard skills?

## What this project does

1. **Collect** the public Built In snapshot. Other public sources can be added later if more coverage is needed.
2. **Filter** postings by year and location.
3. **Extract** hard skills, soft skills, years of experience, and degree requirements from the posting text.
4. **Keep** CS jobs that match the candidate profile.
5. **Group** eligible jobs by shared hard skills and assign a unifying title.
6. **Export** eligible jobs, skill groups, and skill rankings.

## Pipeline

```text
Built In snapshot  ->  2026 region slice  ->  eligible CS jobs  ->  skill groups and rankings
```

| Stage | Command | Output |
| --- | --- | --- |
| Collection | `python -m jobskills download` | `data/raw/builtin_jobs.parquet` |
| Cleaning | `python -m jobskills filter-2026 --region socal\|us` | `data/interim/*_2026_builtin.parquet` |
| Extraction and eligibility | `python -m jobskills build-eligible --region socal\|us` | eligible jobs, skill groups, and rankings in `data/processed/` |

## Current scope

- **Field:** computer science and related technical roles
- **Locations:** Southern California, San Diego to Los Angeles, and the whole United States
- **Source:** Stapply Built In snapshot
- **Posting dates:** 2026
- **Candidate profile:** bachelor's with 2 years or less, master's with little or no experience, or entry-level postings when requirements are unstated
- **Grouping:** shared hard skills, not a preset title taxonomy

## Data source

The current source is the [Stapply Built In snapshot](https://data.stapply.ai/sources), downloaded on 2026-12-17. Built In is a tech job board. The local file has 323,458 postings, almost all dated 2026, with descriptions on nearly every row.

Structured `skill_requirements` and `experience` columns are empty, so skills and years of experience are extracted from the description text.

Download with `python -m jobskills download`. No Kaggle login is required. The file is CC0.

| Dataset | Why it is useful | Notes |
| --- | --- | --- |
| [Stapply Built In](https://data.stapply.ai/sources) | Current tech postings with titles, locations, dates, and full descriptions | Source used by this repo |
| [Stapply Greenhouse / Lever / Ashby](https://data.stapply.ai/sources) | Additional 2025-2026 tech ATS postings with descriptions | Not used yet; would add CS coverage |
| [Fliar Job Postings 2026](https://huggingface.co/datasets/fliarbi/job-postings-2026) | Structured skills and `experience_years` for Jan-Jun 2026 | Sample only, no descriptions |

## Tech stack

- **Python 3.12+**
- **venv + pip** with `requirements.txt`
- **pandas** / **NumPy** for tabular data work
- **pytest** for unit tests

## Repository layout

```text
JobSkills/
├── data/
│   ├── raw/            # downloaded source files, kept out of git
│   ├── interim/        # 2026 region slices
│   ├── processed/      # eligible jobs, groups, and rankings
│   └── external/       # supporting lookup files
├── documentation/
│   ├── README.md
│   ├── project-status.md
│   ├── resume-skill-brief.md
│   ├── polish-next-steps.md
│   └── commits/        # one folder per commit, with notes on what was added
├── notebooks/          # exploratory analysis
├── src/jobskills/      # collection, filtering, extraction, and grouping code
├── tests/              # unit tests
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Setup

1. Clone the repository.
2. Create and activate a virtual environment:

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
```

On Windows Git Bash, that activation path is the one above. In PowerShell, use `.venv\Scripts\Activate.ps1`.

3. Install dependencies and the local package:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

4. Copy `.env.example` to `.env` only if a later download or API step needs credentials. Do not commit secrets.

5. Recreate the local datasets. Source, interim, and processed files stay local and are ignored by git. `--region` accepts `socal` or `us`, and `socal` is the default.

```bash
python -m jobskills download
python -m jobskills filter-2026 --region socal
python -m jobskills build-eligible --region socal
python -m jobskills filter-2026 --region us
python -m jobskills build-eligible --region us
```

`python -m jobskills filter-socal-2026` is an alias for the Southern California filter.

6. Run tests:

```bash
pytest
```

## Data and ethics

Job postings can include personal or company-sensitive details. This project should:

- Collect only data needed for skill and experience analysis
- Prefer public datasets and official APIs before any live site collection
- Respect each site's terms of service, robots rules, and rate limits
- Store raw files locally and keep them out of version control
- Avoid committing credentials, session cookies, or personal data

## Status

Eligible jobs keep hard skills and soft skills in separate columns. Skill groups use hard skills only. Each build also writes hard-skill and soft-skill rankings.

Current progress lives in [`documentation/project-status.md`](documentation/project-status.md). The US rankings for resume work are in [`documentation/resume-skill-brief.md`](documentation/resume-skill-brief.md). The next portfolio steps are in [`documentation/polish-next-steps.md`](documentation/polish-next-steps.md). Documentation files are listed in [`documentation/README.md`](documentation/README.md).

## Open decisions

- Whether the skill dictionary should grow beyond the current focused tool list
- Whether groups with no extracted skills need a second parsing pass
- How tightly skill clusters should merge similar jobs
- Whether to add Greenhouse, Lever, or Ashby for broader CS coverage
