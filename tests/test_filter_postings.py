import pandas as pd

from jobskills.filter_postings import filter_socal_year, title_counts


def test_filter_socal_year_keeps_2026_southern_california_rows() -> None:
    df = pd.DataFrame(
        {
            "global_id": ["1", "2", "3", "4"],
            "title": ["Software Engineer", "Software Engineer", "Nurse", "Data Engineer"],
            "company": ["A", "B", "C", "D"],
            "location": [
                "San Diego, CA, USA",
                "San Francisco, CA, USA",
                "Los Angeles, CA, USA",
                "Pasadena, TX, USA",
            ],
            "posted_at": [
                "2026-03-01T00:00:00+00:00",
                "2026-03-01T00:00:00+00:00",
                "2025-03-01T00:00:00+00:00",
                "2026-03-01T00:00:00+00:00",
            ],
            "description": ["a", "b", "c", "d"],
        }
    )

    filtered = filter_socal_year(df, year=2026)

    assert list(filtered["global_id"]) == ["1"]
    assert list(title_counts(filtered)["title"]) == ["Software Engineer"]
