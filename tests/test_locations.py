from jobskills.locations import is_southern_california, is_united_states, normalize_location


def test_normalize_location_collapses_whitespace() -> None:
    assert normalize_location("  San   Diego, CA ") == "san diego, ca"


def test_southern_california_matches_core_cities() -> None:
    assert is_southern_california("San Diego, CA")
    assert is_southern_california("Irvine, California")
    assert is_southern_california("Los Angeles Metropolitan Area, CA")
    assert is_southern_california("Beverly Hills, CA, USA")
    assert is_southern_california("Ontario, CA, USA")
    assert is_southern_california("New York, NY, USA; Los Angeles, CA, USA")


def test_southern_california_rejects_other_regions() -> None:
    assert not is_southern_california("San Francisco, CA")
    assert not is_southern_california("Seattle, WA")
    assert not is_southern_california("Pasadena, TX, USA")
    assert not is_southern_california("Glendale, AZ, USA")
    assert not is_southern_california("San Marcos, TX, USA")
    assert not is_southern_california("Ontario, ON, CAN")
    assert not is_southern_california("Norwalk, CT, USA")
    assert not is_southern_california("Orangeburg, SC, USA")
    assert not is_southern_california("Los Angeles, Arequipa, PER")
    assert not is_southern_california("")
    assert not is_southern_california(None)


def test_united_states_uses_country_code() -> None:
    assert is_united_states("Austin, TX, USA", "US")
    assert is_united_states("Remote, USA", None)
    assert not is_united_states("Toronto, ON, CAN", "CA")
    assert not is_united_states("", None)
