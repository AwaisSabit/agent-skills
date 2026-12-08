from search import find_duplicates


def test_empty_list():
    assert find_duplicates([]) == []


def test_no_duplicates():
    assert find_duplicates(["ali", "sara", "omar"]) == []


def test_duplicates_in_first_seen_order():
    assert find_duplicates(["ali", "sara", "ali", "omar", "sara"]) == ["ali", "sara"]


def test_all_same():
    assert find_duplicates(["ali", "ali", "ali"]) == ["ali"]
