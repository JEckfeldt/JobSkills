import pandas as pd

from jobskills.filter_postings import filter_region_year, filter_socal_year, title_counts
from jobskills.locations import is_united_states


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


def test_filter_region_year_keeps_us_rows() -> None:
    df = pd.DataFrame(
        {
            "global_id": ["1", "2", "3"],
            "title": ["Software Engineer", "Software Engineer", "Software Engineer"],
            "company": ["A", "B", "C"],
            "location": ["San Diego, CA, USA", "Austin, TX, USA", "Toronto, ON, CAN"],
            "country_iso": ["US", "US", "CA"],
            "posted_at": [
                "2026-03-01T00:00:00+00:00",
                "2026-04-01T00:00:00+00:00",
                "2026-04-01T00:00:00+00:00",
            ],
            "description": ["a", "b", "c"],
        }
    )

    filtered = filter_region_year(df, region="us", year=2026)

    assert list(filtered["global_id"]) == ["1", "2"]
    assert is_united_states("Austin, TX, USA", "US")
    assert not is_united_states("Toronto, ON, CAN", "CA")
