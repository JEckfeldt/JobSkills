"""Identify computer science and related technical roles from titles."""

from __future__ import annotations

import re

CS_TITLE_PATTERNS = (
    r"software",
    r"developer",
    r"programmer",
    r"full[- ]?stack",
    r"front[- ]?end",
    r"back[- ]?end",
    r"web engineer",
    r"data scientist",
    r"data engineer",
    r"data analyst",
    r"machine learning",
    r"\bml\b",
    r"mlops",
    r"ai engineer",
    r"deep learning",
    r"computer vision",
    r"nlp",
    r"devops",
    r"site reliability",
    r"\bsre\b",
    r"platform engineer",
    r"cloud engineer",
    r"security engineer",
    r"cyber",
    r"infosec",
    r"application security",
    r"qa engineer",
    r"quality engineer",
    r"software test",
    r"sdet",
    r"automation engineer",
    r"database",
    r"\bsql\b",
    r"bi developer",
    r"analytics engineer",
    r"business intelligence",
    r"systems engineer",
    r"network engineer",
    r"it support",
    r"help desk",
    r"desktop support",
    r"firmware",
    r"embedded",
    r"compiler",
    r"research engineer",
    r"research scientist",
)

NON_CS_TITLE_PATTERNS = (
    r"account executive",
    r"account manager",
    r"accountant",
    r"accounting",
    r"sales",
    r"marketing",
    r"recruiter",
    r"human resources",
    r"\bhr\b",
    r"mechanical",
    r"civil",
    r"structural",
    r"structures",
    r"aerospace",
    r"avionics",
    r"plumbing",
    r"materials",
    r"property risk",
    r"chemical engineer",
    r"industrial engineer",
    r"manufacturing engineer",
    r"manufacturing test",
    r"electrical engineer",
    r"nurse",
    r"attorney",
    r"counsel",
)

_CS = re.compile("|".join(CS_TITLE_PATTERNS), re.IGNORECASE)
_NON_CS = re.compile("|".join(NON_CS_TITLE_PATTERNS), re.IGNORECASE)
_TECH_INTERN = re.compile(
    r"\b(software|developer|data|machine learning|ml|ai|cyber|security|devops|\bit\b)\b.*\bintern|\bintern\b.*\b(software|developer|data|machine learning|ml|ai|cyber|security|devops|\bit\b)\b",
    re.IGNORECASE,
)
_STRONG_CS = re.compile(
    r"software|developer|programmer|data scientist|data engineer|machine learning|cyber|devops",
    re.IGNORECASE,
)


def is_cs_tech_role(title: str | None) -> bool:
    text = "" if title is None else str(title)
    if not text.strip():
        return False
    if _NON_CS.search(text) and not _STRONG_CS.search(text):
        return False
    if _CS.search(text):
        return True
    return bool(_TECH_INTERN.search(text))
