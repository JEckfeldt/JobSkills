from jobskills.locations import is_southern_california, normalize_location


def test_normalize_location_collapses_whitespace() -> None:
    assert normalize_location("  San   Diego, CA ") == "san diego, ca"


def test_southern_california_matches_core_cities() -> None:
    assert is_southern_california("San Diego, CA")
    assert is_southern_california("Irvine, California")
    assert is_southern_california("Los Angeles Metropolitan Area")


def test_southern_california_rejects_other_regions() -> None:
    assert not is_southern_california("San Francisco, CA")
    assert not is_southern_california("Seattle, WA")
    assert not is_southern_california("")
    assert not is_southern_california(None)
