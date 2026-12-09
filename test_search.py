from jobfeed.feed import load, search, fresher_feed, min_years, normalize_city

JOBS = load("data/jobs.json")


def test_fresher_only_default_excludes_experienced():
    assert all(min_years(j["experience"]) <= 1 for j in search(JOBS))


def test_city_alias_and_case():
    assert {j["city"] for j in search(JOBS, city="bangalore")} == {"Bengaluru"}
    assert {j["city"] for j in search(JOBS, city=" PUNE ")} == {"Pune"}


def test_role_contains_is_case_insensitive():
    r = search(JOBS, role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)


def test_sorted_newest_first():
    d = [j["posted_on"] for j in search(JOBS)]
    assert d == sorted(d, reverse=True)


def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))


def test_no_match_and_empty_inputs():
    assert search(JOBS, city="Atlantis") == []
    assert search([]) == []
    assert len(search(JOBS, city="", role_contains="")) == len(search(JOBS))


def test_no_duplicates_in_results():
    r = search(JOBS, fresher_only=False)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in r]
    assert len(keys) == len(set(keys))


def test_min_years_formats():
    assert [min_years(x) for x in ["0 to 1 year", "Freshers welcome", "2+ years", "3-5 years", None, "n/a"]] == [0, 0, 2, 3, None, None]


def test_feed_matches_search_without_filters():
    assert len(fresher_feed(JOBS)) == len(search(JOBS))
