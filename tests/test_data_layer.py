import pytest

from src.data_layer import add_profile, connect, list_profiles


@pytest.fixture
def conn():
    return connect(":memory:")  # a throwaway database for each test


def test_saved_profile_can_be_read_back(conn):
    add_profile(conn, " Sam ", "DA F26", ["Loops", "Testing"])
    saved = list_profiles(conn)[0]
    assert saved["name"] == "Sam"
    assert saved["cohort"] == "DA F26"
    assert saved["topics"] == ["Loops", "Testing"]


@pytest.mark.parametrize(
    "name, cohort, topics",
    [
        ("  ", "DA F26", ["Loops"]),
        ("Sam", None, ["Loops"]),
        ("Sam", "DA F26", []),
    ],
)
def test_missing_information_is_rejected(conn, name, cohort, topics):
    with pytest.raises(ValueError):
        add_profile(conn, name, cohort, topics)
    assert list_profiles(conn) == []


@pytest.mark.parametrize("second_name", ["sam lee", "Sam   Lee"])
def test_same_person_cannot_be_added_twice(conn, second_name):
    add_profile(conn, "Sam Lee", "DA F26", ["Loops"])
    with pytest.raises(ValueError):
        add_profile(conn, second_name, "DA F26", ["Classes"])
    assert len(list_profiles(conn)) == 1
