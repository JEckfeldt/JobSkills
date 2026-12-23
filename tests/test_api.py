from pathlib import Path

import pandas as pd
from fastapi.testclient import TestClient

from jobskills.api import app


def _write_sample_data(processed_dir: Path) -> None:
    jobs = pd.DataFrame(
        {
            "global_id": ["job-1", "job-2", "job-3"],
            "title": ["Python Engineer", "Java Developer", "Support Analyst"],
            "company": ["Acme", "Beta", "Gamma"],
            "location": ["San Diego, CA", "Austin, TX", "Remote"],
            "min_years": [1, 2, None],
            "skills": ["python|sql", "java|javascript", "excel"],
            "soft_skills": ["communication", "collaboration", "communication"],
            "eligibility_reason": [
                "degree_and_low_experience",
                "degree_and_low_experience",
                "entry_level_unknown_requirements",
            ],
            "unified_title": ["python + sql", "java + javascript", "excel"],
        }
    )
    jobs.to_parquet(processed_dir / "eligible_cs_jobs_us.parquet", index=False)
    pd.DataFrame(
        [{"skill": "python", "postings": 1, "share": 0.3333}, {"skill": "sql", "postings": 1, "share": 0.3333}]
    ).to_csv(processed_dir / "sql_hard_skill_rankings_us.csv", index=False)
    pd.DataFrame([{"skill": "excel", "postings": 1, "share": 0.3333}]).to_csv(
        processed_dir / "sql_tool_rankings_us.csv", index=False
    )
    pd.DataFrame(
        [{"skill": "communication", "postings": 2, "share": 0.6667}]
    ).to_csv(processed_dir / "sql_soft_skill_rankings_us.csv", index=False)


def test_api_returns_rankings_and_filters_jobs(tmp_path: Path, monkeypatch) -> None:
    _write_sample_data(tmp_path)
    monkeypatch.setattr("jobskills.pipeline.DATA_PROCESSED_DIR", tmp_path)
    monkeypatch.setattr("jobskills.sql_rankings.DATA_PROCESSED_DIR", tmp_path)

    client = TestClient(app)
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["regions"]["us"]["jobs"] is True

    hard = client.get("/rankings/hard-skills")
    assert hard.status_code == 200
    assert hard.json()["rankings"][0]["skill"] == "python"

    tools = client.get("/rankings/tools")
    assert tools.json()["rankings"][0]["skill"] == "excel"

    soft = client.get("/rankings/soft-skills")
    assert soft.json()["rankings"][0]["skill"] == "communication"

    python_jobs = client.get("/jobs", params={"skill": "python"})
    assert python_jobs.status_code == 200
    payload = python_jobs.json()
    assert payload["count"] == 1
    assert payload["jobs"][0]["title"] == "Python Engineer"

    java_jobs = client.get("/jobs", params={"skill": "java"})
    assert java_jobs.json()["count"] == 1
    assert java_jobs.json()["jobs"][0]["title"] == "Java Developer"


def test_api_rejects_unknown_region() -> None:
    client = TestClient(app)
    response = client.get("/rankings/hard-skills", params={"region": "mars"})
    assert response.status_code == 400


def test_api_missing_data_returns_404(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr("jobskills.pipeline.DATA_PROCESSED_DIR", tmp_path)
    monkeypatch.setattr("jobskills.sql_rankings.DATA_PROCESSED_DIR", tmp_path)
    client = TestClient(app)
    response = client.get("/jobs")
    assert response.status_code == 404
