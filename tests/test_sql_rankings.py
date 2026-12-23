from pathlib import Path

import pandas as pd

from jobskills.extract import SKILL_ALIASES, TOOL_SKILLS, skill_category
from jobskills.group import skill_rankings
from jobskills.sql_rankings import load_jobs_into_sqlite, query_rankings, write_sql_rankings


def _sample_jobs() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "global_id": ["job-1", "job-2", "job-3"],
            "title": ["Python Engineer", "Data Analyst", "Frontend Engineer"],
            "company": ["Acme", "Acme", "Beta"],
            "location": ["San Diego, CA", "Remote", "Los Angeles, CA"],
            "min_years": [1, 2, None],
            "skills": ["python|sql|aws", "python|excel|sql", "javascript|git"],
            "soft_skills": ["communication", "communication|documentation", ""],
            "eligibility_reason": [
                "degree_and_low_experience",
                "degree_and_low_experience",
                "entry_level_unknown_requirements",
            ],
            "skill_group_id": [1, 1, 2],
            "unified_title": ["python + sql", "python + sql", "javascript + git"],
        }
    )


def test_tool_skills_are_in_the_dictionary() -> None:
    assert TOOL_SKILLS <= set(SKILL_ALIASES)
    assert skill_category("python") == "hard_skill"
    assert skill_category("aws") == "tool"
    assert skill_category("git") == "tool"


def test_sql_rankings_split_hard_skills_tools_and_soft_skills(tmp_path: Path) -> None:
    jobs = _sample_jobs()
    result = write_sql_rankings(jobs, region="us", output_dir=tmp_path)

    hard = result.hard_rankings.set_index("skill")
    tools = result.tool_rankings.set_index("skill")
    soft = result.soft_rankings.set_index("skill")

    assert hard.loc["python", "postings"] == 2
    assert hard.loc["sql", "postings"] == 2
    assert hard.loc["javascript", "postings"] == 1
    assert "aws" not in hard.index
    assert "excel" not in hard.index

    assert tools.loc["aws", "postings"] == 1
    assert tools.loc["excel", "postings"] == 1
    assert tools.loc["git", "postings"] == 1
    assert "python" not in tools.index

    assert soft.loc["communication", "postings"] == 2
    assert soft.loc["documentation", "postings"] == 1
    assert hard.loc["python", "share"] == 0.6667

    assert result.db_path.exists()
    assert result.hard_rankings_path.name == "sql_hard_skill_rankings_us.csv"
    assert result.tool_rankings_path.name == "sql_tool_rankings_us.csv"
    assert result.soft_rankings_path.name == "sql_soft_skill_rankings_us.csv"


def test_sql_counts_match_pandas_rankings(tmp_path: Path) -> None:
    jobs = _sample_jobs()
    db_path = tmp_path / "jobskills_us.sqlite"
    load_jobs_into_sqlite(jobs, db_path)

    pandas_hard = skill_rankings(jobs, "skills").set_index("skill")["postings"]
    sql_hard = query_rankings(db_path, "hard_skill_rankings.sql").set_index("skill")["postings"]
    sql_tools = query_rankings(db_path, "tool_rankings.sql").set_index("skill")["postings"]
    combined = pd.concat([sql_hard, sql_tools]).sort_index()

    assert combined.to_dict() == pandas_hard.sort_index().to_dict()

    pandas_soft = skill_rankings(jobs, "soft_skills").set_index("skill")["postings"]
    sql_soft = query_rankings(db_path, "soft_skill_rankings.sql").set_index("skill")["postings"]
    assert sql_soft.sort_index().to_dict() == pandas_soft.sort_index().to_dict()


def test_sql_rankings_handle_empty_jobs(tmp_path: Path) -> None:
    empty = _sample_jobs().iloc[0:0]
    result = write_sql_rankings(empty, region="socal", output_dir=tmp_path)
    assert result.hard_rankings.empty
    assert result.tool_rankings.empty
    assert result.soft_rankings.empty
    assert result.hard_rankings_path.name == "sql_hard_skill_rankings.csv"
