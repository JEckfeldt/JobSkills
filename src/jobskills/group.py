"""Group eligible jobs by shared hard skills and assign unifying titles."""

from __future__ import annotations

from collections import Counter

import pandas as pd


def _skill_set(value: str | None) -> set[str]:
    if not value:
        return set()
    return {part for part in str(value).split("|") if part}


def _jaccard(left: set[str], right: set[str]) -> float:
    if not left and not right:
        return 1.0
    union = left | right
    if not union:
        return 0.0
    return len(left & right) / len(union)


def unifying_title(skills: list[str]) -> str:
    if not skills:
        return "Skills not listed"
    return " + ".join(skills[:3])


def assign_skill_groups(df: pd.DataFrame, threshold: float = 0.4) -> pd.DataFrame:
    """Cluster jobs by Jaccard overlap of hard skills. Soft skills are ignored."""
    grouped = df.copy()
    skill_sets = [_skill_set(value) for value in grouped.get("skills", pd.Series(dtype=str))]
    order = sorted(range(len(grouped)), key=lambda idx: len(skill_sets[idx]), reverse=True)

    clusters: list[dict[str, object]] = []
    assignments = [0] * len(grouped)

    for idx in order:
        skills = skill_sets[idx]
        best_id = None
        best_score = 0.0
        for cluster in clusters:
            score = _jaccard(skills, cluster["skills"])  # type: ignore[arg-type]
            if score > best_score:
                best_score = score
                best_id = int(cluster["id"])
        if best_id is None or best_score < threshold:
            best_id = len(clusters) + 1
            clusters.append({"id": best_id, "skills": set(skills)})
        else:
            for cluster in clusters:
                if cluster["id"] == best_id:
                    cluster["skills"] = set(cluster["skills"]) | skills  # type: ignore[arg-type]
                    break
        assignments[idx] = best_id

    grouped["skill_group_id"] = assignments
    titles: dict[int, str] = {}
    for group_id, group_df in grouped.groupby("skill_group_id"):
        counts: Counter[str] = Counter()
        for value in group_df["skills"]:
            counts.update(_skill_set(value))
        top_skills = [skill for skill, _ in counts.most_common(3)]
        titles[int(group_id)] = unifying_title(top_skills)
    grouped["unified_title"] = grouped["skill_group_id"].map(titles)
    return grouped


def skill_rankings(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Count how often each skill in `column` appears across the job table."""
    counts: Counter[str] = Counter()
    for value in df.get(column, pd.Series(dtype=str)):
        counts.update(_skill_set(value))
    total = int(len(df))
    rows = [
        {
            "skill": skill,
            "postings": int(count),
            "share": 0.0 if total == 0 else round(count / total, 4),
        }
        for skill, count in counts.most_common()
    ]
    return pd.DataFrame(rows, columns=["skill", "postings", "share"])


def skill_group_summary(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for group_id, group_df in df.groupby("skill_group_id"):
        counts: Counter[str] = Counter()
        for value in group_df["skills"]:
            counts.update(_skill_set(value))
        years = group_df["min_years"].dropna()
        rows.append(
            {
                "skill_group_id": int(group_id),
                "unified_title": group_df["unified_title"].iloc[0],
                "postings": int(len(group_df)),
                "top_skills": "|".join(skill for skill, _ in counts.most_common(8)),
                "median_min_years": None if years.empty else float(years.median()),
                "example_source_titles": " | ".join(group_df["title"].head(5).astype(str)),
            }
        )
    summary = pd.DataFrame(rows)
    if summary.empty:
        return summary
    return summary.sort_values(["postings", "unified_title"], ascending=[False, True]).reset_index(drop=True)
