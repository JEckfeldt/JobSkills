# JobSkills

JobSkills is a Python and data science project that builds a cleaned dataset of computer science job postings and measures how titles relate to requested skills, years of experience, and other notable posting details.

The pipeline can filter 2026 postings for Southern California, from San Diego through Los Angeles, or for the whole United States. Job-title groups are decided after the data is in, by clustering the skills and requirements that actually appear.

The goal is to turn unstructured job ads into a structured dataset that can answer questions such as:

- Which skills show up most often for a given job title?
- How many years of experience are typically requested?
- How do skill and experience requirements differ across titles, seniority levels, and locations?
- After enough postings are collected, which titles cluster together into useful role groups?

## What this project does

1. **Collect** public job-posting datasets first. Official APIs or site collection can be added later if the datasets are missing fields or location coverage.
2. **Parse** each posting into fields such as title, company, location, description, and listed requirements.
3. **Extract** requested skills, years of experience, education, and related signals from the posting text.
4. **Analyze** the cleaned dataset to connect job titles with skills, experience, and other attributes.
5. **Group** similar titles after the data is in, using the titles and requirements that actually appear.
6. **Export** a cleaned dataset of titles, skills, years of experience, and related fields.

## Planned pipeline

```text
public datasets  ->  raw postings  ->  cleaned records  ->  extracted skills / experience  ->  grouped titles
```

| Stage | Purpose |
| --- | --- |
| Collection | Load public datasets, then add APIs or site collection only as needed |
| Cleaning | Normalize titles, locations, dates, and text |
| Extraction | Identify skills, years of experience, and other requirements |
| Analysis | Aggregate and compare requirements by job title |
| Grouping | Cluster similar titles from the collected postings |
| Export | Write the cleaned analysis dataset |

## Current scope

- **Field:** computer science and related technical roles
- **Locations:** Southern California, San Diego to Los Angeles, and the whole United States
- **Title groups:** decide from the collected data, not from a preset taxonomy
- **First deliverable:** a cleaned dataset of titles, skills, and years of experience
- **Posting dates:** 2025 or 2026 only

## Candidate public datasets

The first source is the [Stapply Built In snapshot](https://data.stapply.ai/sources), refreshed on 2026-12-17. Built In is a tech job board, and every posting in the current file is dated from April 2025 through December 2026.

A remote check of that file found:

- 323,458 postings, almost all dated 2026
- full job descriptions on nearly every row
- 8,253 postings whose location text matches the first Southern California city list
- about 2,000 of those Southern California rows with CS-like titles
- years-of-experience language in most of those CS-like descriptions
- empty structured `skill_requirements` and `experience` columns, so skills and years of experience will be extracted from the description text

Download the Parquet file from [data.stapply.ai](https://data.stapply.ai/sources) into `data/raw/`. No Kaggle login is required. The file is CC0.

| Dataset | Why it is useful | Notes |
| --- | --- | --- |
| [Stapply Built In](https://data.stapply.ai/sources) | Current tech postings with titles, locations, dates, and full descriptions | Primary source; extract skills and experience from descriptions |
| [Stapply Greenhouse / Lever / Ashby](https://data.stapply.ai/sources) | Additional 2025-2026 tech ATS postings with descriptions | Useful later if Built In needs more CS coverage |
| [Fliar Job Postings 2026](https://huggingface.co/datasets/fliarbi/job-postings-2026) | Structured skills and `experience_years` for Jan-Jun 2026 | 6% sample, no descriptions, CC BY-NC; secondary check only |

If these files cannot support CS analysis, the next collection options are official APIs such as [USAJOBS](https://developer.usajobs.gov/) or [Adzuna](https://developer.adzuna.com/), then site collection only where terms allow it.

## Tech stack

- **Python 3.12+**
- **venv + pip** with `requirements.txt`
- **pandas** / **NumPy** for tabular data work
- **Jupyter** notebooks for exploration
- **pytest** for unit tests
- HTML parsing later, if live collection is needed

## Repository layout

```text
JobSkills/
├── data/
│   ├── raw/            # downloaded source files, kept out of git
│   ├── interim/        # partially cleaned tables
│   ├── processed/      # cleaned analysis dataset
│   └── external/       # supporting lookup files
├── documentation/
│   ├── project-status.md
│   └── commits/        # one folder per commit, with notes on what was added
├── notebooks/          # exploratory analysis
├── src/jobskills/      # collection, parsing, extraction, and analysis code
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

5. Download the Built In Parquet snapshot and keep the 2026 rows for a location. Source and interim files stay local and are ignored by git. `--region` accepts `socal` or `us`, and `socal` is the default.

```bash
python -m jobskills download
python -m jobskills filter-2026 --region socal
python -m jobskills build-eligible --region socal
python -m jobskills filter-2026 --region us
python -m jobskills build-eligible --region us
```

`python -m jobskills filter-socal-2026` still builds the Southern California slice.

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

The Built In snapshot can be filtered to 2026 Southern California or United States postings, then reduced to CS roles that match the current candidate profile: bachelor's with 2 years or less, master's with little or no experience, or entry-level postings with unstated requirements. Eligible jobs keep hard skills and soft skills in separate columns. Skill groups still use hard skills only, and each build also writes hard-skill and soft-skill rankings.

Current progress and commit notes live in [`documentation/project-status.md`](documentation/project-status.md). The US skill rankings for resume work are in [`documentation/resume-skill-brief.md`](documentation/resume-skill-brief.md).

To recreate the local datasets after cloning:

```bash
python -m jobskills download
python -m jobskills filter-2026 --region socal
python -m jobskills build-eligible --region socal
python -m jobskills filter-2026 --region us
python -m jobskills build-eligible --region us
```

## Open decisions

These can be refined after reviewing the first eligible-job groups:

- Whether the skill dictionary should grow beyond the current focused tool list
- Whether groups with no extracted skills need a second parsing pass
- How tightly skill clusters should merge similar jobs
