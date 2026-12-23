"""Extract hard skills, soft skills, years of experience, and degrees from postings."""

from __future__ import annotations

import re
from typing import Iterable

# Hard skills and tools share one dictionary. Rankings later split languages
# and methods from named products, but extraction stores both in `skills`.
SKILL_ALIASES: dict[str, tuple[str, ...]] = {
    "python": ("python",),
    "java": ("java",),
    "javascript": ("javascript", "java script"),
    "typescript": ("typescript",),
    "c++": ("c++", "cpp"),
    "c#": ("c#", "csharp"),
    "go": ("golang",),
    "rust": ("rust",),
    "sql": ("sql",),
    "r": ("r language",),
    "html": ("html",),
    "css": ("css",),
    "react": ("react",),
    "angular": ("angular",),
    "vue": ("vue", "vue.js"),
    "node": ("node.js", "nodejs"),
    "django": ("django",),
    "flask": ("flask",),
    "spring": ("spring boot", "spring"),
    "aws": ("aws", "amazon web services"),
    "azure": ("azure",),
    "gcp": ("gcp", "google cloud"),
    "docker": ("docker",),
    "kubernetes": ("kubernetes", "k8s"),
    "ci/cd": ("ci/cd", "cicd", "ci cd", "continuous integration", "continuous delivery"),
    "jenkins": ("jenkins",),
    "github actions": ("github actions",),
    "terraform": ("terraform",),
    "linux": ("linux",),
    "git": ("git", "github", "gitlab"),
    "pandas": ("pandas",),
    "spark": ("spark", "pyspark"),
    "pytorch": ("pytorch",),
    "tensorflow": ("tensorflow",),
    "scikit-learn": ("scikit-learn", "sklearn"),
    "nlp": ("nlp", "natural language"),
    "computer vision": ("computer vision", "opencv"),
    "tableau": ("tableau",),
    "power bi": ("power bi", "powerbi"),
    "mongodb": ("mongodb", "mongo"),
    "postgresql": ("postgresql", "postgres"),
    "mysql": ("mysql",),
    "redis": ("redis",),
    "kafka": ("kafka",),
    "graphql": ("graphql",),
    "rest": ("rest api", "restful"),
    "api": ("api", "apis", "application programming interface"),
    "excel": ("excel", "microsoft excel"),
    "jira": ("jira",),
    "windows": ("windows",),
    "powershell": ("powershell",),
    "etl": ("etl",),
    "snowflake": ("snowflake",),
    "llm": ("llm", "llms", "large language model", "large language models"),
    "agile": ("agile",),
    "scrum": ("scrum",),
}

# Named products, platforms, and workplace tools. Everything else in
# SKILL_ALIASES is treated as a hard skill: languages, methods, and frameworks.
TOOL_SKILLS = frozenset(
    {
        "aws",
        "azure",
        "gcp",
        "docker",
        "kubernetes",
        "jenkins",
        "github actions",
        "terraform",
        "git",
        "tableau",
        "power bi",
        "mongodb",
        "postgresql",
        "mysql",
        "redis",
        "kafka",
        "excel",
        "jira",
        "windows",
        "powershell",
        "snowflake",
    }
)

SOFT_SKILL_ALIASES: dict[str, tuple[str, ...]] = {
    "communication": (
        "communication",
        "communicate",
        "written and verbal",
        "verbal and written",
        "written communication",
        "verbal communication",
    ),
    "collaboration": (
        "collaboration",
        "collaborate",
        "collaborative",
        "teamwork",
        "team player",
        "work with others",
    ),
    "problem-solving": ("problem-solving", "problem solving", "solve problems"),
    "analytical thinking": ("analytical thinking", "analytical skills", "analytical"),
    "attention to detail": (
        "attention to detail",
        "detail-oriented",
        "detail oriented",
    ),
    "documentation": ("documentation", "documenting", "write documentation"),
}

_YEARS = re.compile(
    r"(?P<min>\d+)\s*(?:\+|plus)?\s*(?:(?:-|to|–)\s*(?P<max>\d+)\s*)?(?:\+|plus)?\s*(?:years|yrs)\b",
    re.IGNORECASE,
)
_COMPANY_AGE = re.compile(
    r"(?:in business|founded|for over|more than)\s+\d+\s*(?:\+|plus)?\s*years",
    re.IGNORECASE,
)
_BACHELOR = re.compile(r"bachelor|b\.?s\.?\b|undergraduate degree", re.IGNORECASE)
_MASTER = re.compile(
    r"master(?:'s|s)?\s+degree|master of\b|m\.s\.|ms degree",
    re.IGNORECASE,
)
_PHD = re.compile(r"ph\.?d|doctorate", re.IGNORECASE)
_ENTRY = re.compile(
    r"entry[- ]level|new grad(?:uate)?|junior|\bintern(?:ship)?\b|early career|0\s*-\s*1\s*years|no experience",
    re.IGNORECASE,
)
_SENIOR_TITLE = re.compile(
    r"\b(senior|staff|principal|manager|director|head of|lead)\b",
    re.IGNORECASE,
)


def _normalize_text(value: str | None) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def extract_min_years(text: str | None) -> int | None:
    """Return the lowest stated years-of-experience requirement."""
    cleaned = _COMPANY_AGE.sub(" ", _normalize_text(text))
    years: list[int] = []
    for match in _YEARS.finditer(cleaned):
        years.append(int(match.group("min")))
    if years:
        return min(years)
    if re.search(r"no experience|experience not required|0\s*years", cleaned, re.IGNORECASE):
        return 0
    return None


def extract_degrees(text: str | None) -> dict[str, bool]:
    cleaned = _normalize_text(text)
    return {
        "bachelor": bool(_BACHELOR.search(cleaned)),
        "master": bool(_MASTER.search(cleaned)),
        "phd": bool(_PHD.search(cleaned)),
    }


def looks_entry_level(title: str | None, text: str | None) -> bool:
    blob = f"{_normalize_text(title)} {_normalize_text(text)}"
    return bool(_ENTRY.search(blob))


def is_senior_title(title: str | None) -> bool:
    return bool(_SENIOR_TITLE.search(_normalize_text(title)))


def _alias_pattern(alias: str) -> re.Pattern[str]:
    escaped = re.escape(alias.lower())
    if re.search(r"[^a-z0-9]", alias.lower()):
        return re.compile(escaped)
    return re.compile(rf"\b{escaped}\b")


_SKILL_PATTERNS = {
    skill: tuple(_alias_pattern(alias) for alias in aliases)
    for skill, aliases in SKILL_ALIASES.items()
}
_SOFT_SKILL_PATTERNS = {
    skill: tuple(_alias_pattern(alias) for alias in aliases)
    for skill, aliases in SOFT_SKILL_ALIASES.items()
}


def _extract_from_patterns(text: str | None, patterns_by_skill: dict[str, tuple[re.Pattern[str], ...]]) -> list[str]:
    cleaned = _normalize_text(text).lower()
    found: list[str] = []
    for skill, patterns in patterns_by_skill.items():
        if any(pattern.search(cleaned) for pattern in patterns):
            found.append(skill)
    return found


def extract_skills(text: str | None) -> list[str]:
    """Return hard skills and tools found in the posting text."""
    return _extract_from_patterns(text, _SKILL_PATTERNS)


def skill_category(skill: str) -> str:
    """Return `tool` for named products and `hard_skill` for everything else."""
    return "tool" if skill in TOOL_SKILLS else "hard_skill"


def extract_soft_skills(text: str | None) -> list[str]:
    """Return the core soft skills found in the posting text."""
    return _extract_from_patterns(text, _SOFT_SKILL_PATTERNS)


def skills_to_text(skills: Iterable[str]) -> str:
    """Join extracted skills into the pipe-separated value stored on each job."""
    return "|".join(skills)
