import pytest

from src.data_layer import (
    add_question,
    accept_and_solve,
    connect,
    list_profiles,
    list_questions,
    list_suggested_for,
    login_user,
    register_user,
)


def add_profile(conn, name, cohort, topics):
    """Register a test account (the username is the name)."""
    register_user(conn, name, "test-password", name.strip(), cohort, topics)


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


def user_id(conn, username):
    return login_user(conn, username, "test-password")["id"]


def test_helpers_from_other_cohorts_come_first_and_never_the_asker(conn):
    add_profile(conn, "Dana", "SWE F26 Telos", ["Loops"])  # the asker
    add_profile(conn, "Carol", "SWE F26 Telos", ["Loops"])
    add_profile(conn, "Bob", "DA F26", ["Loops"])
    suggested = add_question(conn, user_id(conn, "dana"), "Loops", "How?")
    assert suggested == ["Bob", "Carol"]


def test_same_display_name_does_not_share_questions(conn):
    register_user(conn, "sam1", "test-password", "Sam", "DA F26", ["Functions"])
    register_user(conn, "sam2", "test-password", "Sam", "DA F26", ["Loops"])
    add_profile(conn, "Asker", "SWE F26 Telos", ["Loops"])
    add_question(conn, user_id(conn, "asker"), "Functions", "Return values?")
    assert len(list_suggested_for(conn, user_id(conn, "sam1"))) == 1
    assert list_suggested_for(conn, user_id(conn, "sam2")) == []
