from jobskills.eligibility import eligibility_reason, is_eligible_job
from jobskills.extract import extract_degrees, extract_min_years, extract_skills, extract_soft_skills
from jobskills.group import skill_rankings
from jobskills.group import assign_skill_groups, unifying_title
from jobskills.roles import is_cs_tech_role
import pandas as pd


def test_extract_min_years_ignores_company_age() -> None:
    text = "We have been in business for over 50 years. Requires 2 years of Python experience."
    assert extract_min_years(text) == 2


def test_extract_min_years_uses_range_floor() -> None:
    assert extract_min_years("Experience Required: 1-3 years") == 1


def test_extract_degrees_and_skills() -> None:
    text = "Bachelor's degree required. Skills: JavaScript, CI/CD, and AWS."
    degrees = extract_degrees(text)
    assert degrees["bachelor"] is True
    assert extract_skills(text) == ["javascript", "aws", "ci/cd"]
    assert "java" not in extract_skills(text)


def test_extract_focused_tools_and_soft_skills() -> None:
    text = (
        "Build REST APIs and work in Excel and Jira on Windows. "
        "Need strong communication, collaboration, and attention to detail."
    )
    skills = extract_skills(text)
    assert "api" in skills
    assert "excel" in skills
    assert "jira" in skills
    assert "windows" in skills
    assert "rest" in skills
    assert extract_skills("This is an excellent opportunity for the rest of the team.") == []
    assert extract_soft_skills(text) == [
        "communication",
        "collaboration",
        "attention to detail",
    ]


def test_cs_role_filter() -> None:
    assert is_cs_tech_role("Junior Software Engineer")
    assert is_cs_tech_role("Data Science Intern")
    assert not is_cs_tech_role("Account Executive")
    assert not is_cs_tech_role("Mechanical Engineer")
    assert not is_cs_tech_role("Junior Avionics Test Engineer")
    assert is_cs_tech_role("Intern - Manufacturing Software Engineering")


def test_eligibility_keeps_matching_candidate_jobs() -> None:
    assert eligibility_reason(
        "Software Engineer",
        "Bachelor's degree and 2 years of experience. Python required.",
    ) == "degree_and_low_experience"
    assert eligibility_reason(
        "Machine Learning Engineer",
        "Master's degree required. No experience necessary.",
    ) == "master_no_experience"
    assert eligibility_reason(
        "Software Engineering Intern",
        "Currently pursuing a degree. Work with Python.",
    ) == "entry_level_unknown_requirements"


def test_eligibility_drops_jobs_outside_profile() -> None:
    assert not is_eligible_job("Senior Software Engineer", "Bachelor's and 7+ years of experience.")
    assert not is_eligible_job("Senior Software Engineer", "Bachelor's and 1 year of experience.")
    assert not is_eligible_job("Account Executive", "1 year of sales experience.")
    assert not is_eligible_job("Software Engineer", "Bachelor's degree required.")
    assert extract_degrees("Master Data Management experience")["master"] is False


def test_skill_groups_unify_similar_jobs() -> None:
    df = pd.DataFrame(
        {
            "title": ["Frontend Engineer", "JavaScript Developer"],
            "skills": ["javascript|ci/cd|react", "javascript|ci/cd|html"],
            "min_years": [1, 2],
        }
    )
    grouped = assign_skill_groups(df, threshold=0.4)
    assert grouped["skill_group_id"].nunique() == 1
    assert unifying_title(["javascript", "ci/cd", "react"]) == "javascript + ci/cd + react"
    rankings = skill_rankings(df, "skills")
    assert set(rankings["skill"][:2]) == {"javascript", "ci/cd"}
    assert list(rankings["postings"][:2]) == [2, 2]
